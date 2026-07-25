"""Corpus grounding tests — verbatim presence, whitespace tolerance, floors."""

import pytest

from proposal_engine.corpus import Source, SourceCorpus

TRANSCRIPT = (
    "Nicolas: So the real driver is we need to be re-acknowledged by the funders "
    "before the autumn review.\n"
    "Client: Exactly. And honestly, if we can't articulate the value outward, the "
    "whole programme is at risk."
)


def _corpus() -> SourceCorpus:
    return SourceCorpus.from_sources(
        [Source(id="call-2026-06-02", kind="transcript", text=TRANSCRIPT)]
    )


def test_verbatim_quote_is_grounded():
    c = _corpus()
    assert c.contains("re-acknowledged by the funders before the autumn review", "call-2026-06-02")


def test_whitespace_differences_are_tolerated():
    c = _corpus()
    # newline/indent collapsed — transcripts wrap arbitrarily
    assert c.contains("articulate the value    outward", "call-2026-06-02")


def test_absent_quote_is_not_grounded():
    c = _corpus()
    assert not c.contains("we have a signed contract with the university", "call-2026-06-02")


def test_wrong_source_id_is_not_grounded():
    c = _corpus()
    assert not c.contains("re-acknowledged by the funders", "email-1")


def test_too_short_quote_is_not_grounding():
    c = _corpus()
    assert not c.contains("the funders", "call-2026-06-02")  # 2 words
    assert not SourceCorpus.is_substantive("at risk")


def test_duplicate_source_id_rejected():
    with pytest.raises(ValueError):
        SourceCorpus.from_sources(
            [Source(id="a", kind="email", text="x y z one two three"),
             Source(id="a", kind="email", text="q")]
        )


def test_contains_anywhere_finds_the_source():
    c = _corpus()
    assert c.contains_anywhere("articulate the value outward") == "call-2026-06-02"
    assert c.contains_anywhere("blockchain tokenomics moonshot") is None
