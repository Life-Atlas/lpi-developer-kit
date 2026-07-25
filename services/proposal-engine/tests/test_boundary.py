"""Honest boundary tests — what the grounding contract does NOT catch.

Zero-gaslight: the contract proves a quote is verbatim-present in a named
source. It does NOT prove the quote preserves the source's meaning. A real
fragment can be recombined to mislead (dropping a negation, splicing across a
clause). These tests PIN that limitation so no one mistakes "grounded" for
"honestly represented" — the human roast + consistency sweep in the skill
remains the backstop for misquotation.
"""

from proposal_engine.appendix import parse_appendix
from proposal_engine.corpus import Source, SourceCorpus


def test_negation_stripping_is_NOT_caught_known_limitation():
    """Source says the client does NOT want something; a row quoting only the
    positive fragment still grounds. Documented gap, not a bug in presence."""
    corpus = SourceCorpus.from_sources(
        [
            Source(
                id="call-1",
                kind="transcript",
                text="Client: We would not want everything hosted in the public cloud.",
            )
        ]
    )
    # The misleading fragment IS verbatim-present, so it grounds. This is the
    # known limitation: presence != faithful representation.
    gp = parse_appendix(
        [
            {
                "heard": "want everything hosted in the public cloud",
                "source_id": "call-1",
                "lands": "Governance",
                "smile_stage": "Contextual Intelligence",
            }
        ],
        corpus,
    )
    assert len(gp.rows) == 1  # grounds — hence the human-review backstop exists


def test_pure_invention_IS_caught():
    """The 90% case the contract exists for: a wholly invented claim with no
    verbatim basis is rejected."""
    import pytest

    from proposal_engine.appendix import UngroundedClaim

    corpus = SourceCorpus.from_sources(
        [Source(id="call-1", kind="transcript", text="Client: we care about data sovereignty.")]
    )
    with pytest.raises(UngroundedClaim):
        parse_appendix(
            [
                {
                    "heard": "the client agreed to a 250,000 euro annual retainer",
                    "source_id": "call-1",
                    "lands": "Commercial",
                    "smile_stage": "Reality Emulation",
                }
            ],
            corpus,
        )
