"""The appendix contract — grounding as a type, not a discipline.

The winniio-proposal appendix is the proof a proposal is grounded: one row per
client point, "what we heard → where it lands → SMILE stage", each traced to a
verbatim source. Prose discipline used to enforce it. Here it is a typed
contract: an appendix row whose quote is not verbatim-present in the named
source raises `UngroundedClaim`; a bad SMILE stage or missing field raises
`MalformedRow`. Fabrication becomes a parse error — the exact NOOA lesson
(PredictStrategy, typed returns, no model-written code executed) that landed in
MENTOR's judge, applied to the proposal engine.

`GroundedProposal.to_markdown()` renders the canonical appendix table, so the
skill's output shape is unchanged.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

from proposal_engine.corpus import SourceCorpus
from proposal_engine.smile import SMILE_STAGES, SmileStage

_JSON_BLOCK_HINT = "expected a JSON array of appendix rows"


class AppendixError(ValueError):
    """Base: the appendix is not a valid, fully-grounded set of rows."""


class MalformedRow(AppendixError):
    """A row is missing a field, has a wrong type, or a bad SMILE stage."""


class UngroundedClaim(AppendixError):
    """A row's quote is not verbatim-present in the source it names — the exact
    failure the golden rule exists to catch, turned into a type error."""


@dataclass(frozen=True)
class AppendixRow:
    heard: str  # the client's verbatim words
    source_id: str  # the source those words came from
    lands: str  # where in the proposal this point is used
    smile_stage: SmileStage


@dataclass(frozen=True)
class GroundedProposal:
    """An appendix proven grounded against a corpus. If it exists, every row's
    `heard` was found verbatim in its named source."""

    rows: list[AppendixRow]

    def to_markdown(self) -> str:
        lines = [
            "| What we heard | Where it lands | SMILE stage | Source |",
            "|---|---|---|---|",
        ]
        for r in self.rows:
            heard = r.heard.replace("|", "\\|").replace("\n", " ").strip()
            lands = r.lands.replace("|", "\\|").replace("\n", " ").strip()
            lines.append(f"| {heard} | {lands} | {r.smile_stage} | {r.source_id} |")
        return "\n".join(lines)


def _require(cond: bool, msg: str, exc: type[AppendixError] = MalformedRow) -> None:
    if not cond:
        raise exc(msg)


def _coerce_rows(raw: str | list) -> list:
    if isinstance(raw, str):
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError as e:
            raise MalformedRow(f"{_JSON_BLOCK_HINT}: {e}") from e
    else:
        parsed = raw
    _require(isinstance(parsed, list), _JSON_BLOCK_HINT)
    return parsed


def _parse_row(item: object, corpus: SourceCorpus, pos: int) -> AppendixRow:
    _require(isinstance(item, dict), f"row {pos} is not an object")
    assert isinstance(item, dict)
    for key in ("heard", "source_id", "lands", "smile_stage"):
        _require(key in item, f"row {pos} missing '{key}'")

    heard = item["heard"]
    source_id = item["source_id"]
    lands = item["lands"]
    stage = item["smile_stage"]

    _require(
        isinstance(heard, str) and heard.strip() != "",
        f"row {pos} 'heard' must be a non-empty string",
    )
    _require(
        isinstance(source_id, str) and source_id.strip() != "",
        f"row {pos} 'source_id' must be a non-empty string",
    )
    _require(
        isinstance(lands, str) and lands.strip() != "",
        f"row {pos} 'lands' must be a non-empty string",
    )
    _require(
        isinstance(stage, str) and stage in SMILE_STAGES,
        f"row {pos} 'smile_stage' must be one of {list(SMILE_STAGES)}",
    )

    # Grounding, in order of specificity so the error message is the most useful:
    _require(
        corpus.has(source_id),
        f"row {pos} names source {source_id!r}, which is not in the corpus",
    )
    _require(
        SourceCorpus.is_substantive(heard),
        f"row {pos} quote is too short/generic to ground a claim: {heard!r}",
        UngroundedClaim,
    )
    if not corpus.contains(heard, source_id):
        elsewhere = corpus.contains_anywhere(heard)
        hint = (
            f" (it does appear in {elsewhere!r} — name that source)"
            if elsewhere
            else " (not found in any source — did the client actually say this?)"
        )
        raise UngroundedClaim(
            f"row {pos} quote is not verbatim in source {source_id!r}{hint}: {heard!r}"
        )

    return AppendixRow(
        heard=heard.strip(),
        source_id=source_id.strip(),
        lands=lands.strip(),
        smile_stage=stage,  # type: ignore[arg-type]  # validated against Literal above
    )


def parse_appendix(raw: str | list, corpus: SourceCorpus) -> GroundedProposal:
    """Parse + ground an appendix against the source corpus.

    Raises MalformedRow (shape/stage) or UngroundedClaim (quote not verbatim in
    its named source). A caller generating the appendix from an LLM turns either
    into a retry-as-observation, exactly as MENTOR's judge loop does.
    """
    rows_raw = _coerce_rows(raw)
    _require(len(rows_raw) >= 1, "appendix must have at least one row")
    rows = [_parse_row(item, corpus, i) for i, item in enumerate(rows_raw, start=1)]
    return GroundedProposal(rows=rows)
