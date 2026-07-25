"""North Star proposal engine — the grounding contract.

Public surface: the typed appendix contract that makes an ungrounded proposal
claim a parse error rather than a discipline failure.
"""

from proposal_engine.appendix import (
    AppendixError,
    AppendixRow,
    GroundedProposal,
    MalformedRow,
    UngroundedClaim,
    parse_appendix,
)
from proposal_engine.corpus import Source, SourceCorpus
from proposal_engine.smile import SMILE_STAGES, SmileStage, is_valid_stage

__all__ = [
    "AppendixError",
    "AppendixRow",
    "GroundedProposal",
    "MalformedRow",
    "UngroundedClaim",
    "parse_appendix",
    "Source",
    "SourceCorpus",
    "SMILE_STAGES",
    "SmileStage",
    "is_valid_stage",
]
