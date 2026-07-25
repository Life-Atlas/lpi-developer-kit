"""API surface tests — skipped cleanly if the [api] extra isn't installed."""

import pytest

pytest.importorskip("fastapi")
pytest.importorskip("httpx")  # starlette TestClient transport

from fastapi.testclient import TestClient  # noqa: E402

from proposal_engine.api import app  # noqa: E402

client = TestClient(app)

SOURCES = [
    {
        "id": "call-1",
        "kind": "transcript",
        "text": "Client: the driver is re-acknowledgement by the funders before the review.",
    }
]


def test_grounded_appendix_returns_200_markdown():
    body = {
        "sources": SOURCES,
        "appendix": [
            {
                "heard": "re-acknowledgement by the funders before the review",
                "source_id": "call-1",
                "lands": "Executive summary",
                "smile_stage": "Reality Emulation",
            }
        ],
    }
    r = client.post("/appendix/validate", json=body)
    assert r.status_code == 200
    data = r.json()
    assert data["grounded"] is True
    assert "SMILE stage" in data["markdown"]


def test_ungrounded_claim_returns_422():
    body = {
        "sources": SOURCES,
        "appendix": [
            {
                "heard": "the client signed a five year exclusive contract",
                "source_id": "call-1",
                "lands": "Commercial",
                "smile_stage": "Reality Emulation",
            }
        ],
    }
    r = client.post("/appendix/validate", json=body)
    assert r.status_code == 422
    assert r.json()["error_type"] == "ungrounded_claim"


def test_missing_sources_is_400():
    r = client.post("/appendix/validate", json={"appendix": []})
    assert r.status_code == 400
