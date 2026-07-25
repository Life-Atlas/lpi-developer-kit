"""Appendix contract tests — the core: a fabricated claim is a parse error."""

import json

import pytest

from proposal_engine.appendix import (
    AppendixError,
    GroundedProposal,
    MalformedRow,
    UngroundedClaim,
    parse_appendix,
)
from proposal_engine.corpus import Source, SourceCorpus

TRANSCRIPT = (
    "Client: The real driver is we need to be re-acknowledged by the funders before "
    "the autumn review. If we can't articulate the value outward, the programme is at risk."
)
EMAIL = "We would want everything hosted in Switzerland, and no vendor lock-in whatsoever."


def _corpus() -> SourceCorpus:
    return SourceCorpus.from_sources(
        [
            Source(id="call-06-02", kind="transcript", text=TRANSCRIPT),
            Source(id="email-06-05", kind="email", text=EMAIL),
        ]
    )


def _row(**over) -> dict:
    base = {
        "heard": "re-acknowledged by the funders before the autumn review",
        "source_id": "call-06-02",
        "lands": "Executive summary — the one outcome",
        "smile_stage": "Reality Emulation",
    }
    base.update(over)
    return base


def test_grounded_appendix_parses():
    gp = parse_appendix([_row()], _corpus())
    assert isinstance(gp, GroundedProposal)
    assert len(gp.rows) == 1
    assert gp.rows[0].source_id == "call-06-02"


def test_accepts_json_string_input():
    gp = parse_appendix(json.dumps([_row()]), _corpus())
    assert len(gp.rows) == 1


def test_fabricated_quote_is_ungrounded():
    with pytest.raises(UngroundedClaim):
        parse_appendix(
            [_row(heard="the client committed to a three year exclusive deal")], _corpus()
        )


def test_quote_in_wrong_source_names_the_right_one():
    with pytest.raises(UngroundedClaim) as exc:
        parse_appendix(
            [_row(heard="no vendor lock-in whatsoever", source_id="call-06-02")], _corpus()
        )
    assert "email-06-05" in str(exc.value)  # error points to the correct source


def test_quote_from_second_source_grounds_when_named_correctly():
    gp = parse_appendix(
        [
            _row(
                heard="everything hosted in Switzerland",
                source_id="email-06-05",
                smile_stage="Contextual Intelligence",
            )
        ],
        _corpus(),
    )
    assert gp.rows[0].source_id == "email-06-05"


def test_unknown_source_id_is_malformed():
    with pytest.raises(MalformedRow):
        parse_appendix([_row(source_id="nonexistent")], _corpus())


def test_bad_smile_stage_is_malformed():
    with pytest.raises(MalformedRow):
        parse_appendix([_row(smile_stage="Synergy Realization")], _corpus())


def test_missing_field_is_malformed():
    r = _row()
    del r["lands"]
    with pytest.raises(MalformedRow):
        parse_appendix([r], _corpus())


def test_too_short_quote_is_ungrounded():
    with pytest.raises(UngroundedClaim):
        parse_appendix([_row(heard="the funders")], _corpus())


def test_empty_appendix_rejected():
    with pytest.raises(MalformedRow):
        parse_appendix([], _corpus())


def test_non_list_rejected():
    with pytest.raises(MalformedRow):
        parse_appendix(json.dumps({"heard": "x"}), _corpus())


def test_errors_share_base_for_broad_catch():
    assert issubclass(MalformedRow, AppendixError)
    assert issubclass(UngroundedClaim, AppendixError)


def test_to_markdown_renders_canonical_table():
    gp = parse_appendix([_row()], _corpus())
    md = gp.to_markdown()
    assert "What we heard | Where it lands | SMILE stage | Source" in md
    assert "Reality Emulation" in md
    assert "call-06-02" in md


def test_to_markdown_escapes_pipes():
    gp = parse_appendix(
        [_row(lands="Governance | Commercial")], _corpus()
    )
    assert "Governance \\| Commercial" in gp.to_markdown()
