"""Thin HTTP surface for the grounding contract — the headless (tier 3) door.

One endpoint: POST /appendix/validate takes {sources, appendix} and returns
either the grounded markdown table or a structured grounding error. This is the
gate the roadmap's "questionnaire JSON → FastAPI → claude -p" flow calls before
any proposal is allowed to ship. Kept deliberately minimal (KISS): no auth, no
persistence, no GraphQL — those arrive with real tenants, not before.

Requires the [api] extra (`pip install -e .[api]`); the core contract has no
web dependency, so tests and the skill can use it without FastAPI installed.
"""

from __future__ import annotations

from typing import Any

try:
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse
except ImportError as e:  # pragma: no cover - exercised only without the extra
    raise ImportError("proposal_engine.api requires the [api] extra: pip install -e '.[api]'") from e

from proposal_engine.appendix import AppendixError, UngroundedClaim, parse_appendix
from proposal_engine.corpus import Source, SourceCorpus

app = FastAPI(title="North Star Proposal Engine — grounding gate", version="0.1.0")


def _build_corpus(sources: list[dict[str, Any]]) -> SourceCorpus:
    return SourceCorpus.from_sources(
        [Source(id=s["id"], kind=s.get("kind", "unknown"), text=s["text"]) for s in sources]
    )


@app.post("/appendix/validate")
def validate_appendix(payload: dict[str, Any]) -> JSONResponse:
    """Ground an appendix against provided sources.

    Body: {"sources": [{"id","kind","text"}...], "appendix": [{row}...]}.
    200 -> {"grounded": true, "markdown": ...}
    422 -> {"grounded": false, "error_type": ..., "detail": ...}
    """
    try:
        corpus = _build_corpus(payload["sources"])
    except (KeyError, TypeError, ValueError) as e:
        return JSONResponse(
            status_code=400, content={"grounded": False, "error_type": "bad_request", "detail": str(e)}
        )

    try:
        grounded = parse_appendix(payload["appendix"], corpus)
    except UngroundedClaim as e:
        return JSONResponse(
            status_code=422,
            content={"grounded": False, "error_type": "ungrounded_claim", "detail": str(e)},
        )
    except AppendixError as e:
        return JSONResponse(
            status_code=422,
            content={"grounded": False, "error_type": "malformed", "detail": str(e)},
        )
    except KeyError as e:
        return JSONResponse(
            status_code=400,
            content={"grounded": False, "error_type": "bad_request", "detail": f"missing {e}"},
        )

    return JSONResponse(
        status_code=200,
        content={"grounded": True, "rows": len(grounded.rows), "markdown": grounded.to_markdown()},
    )
