"""The SMILE journey — the six stages every appendix row must map to.

SMILE (Waern 2026, DOI 10.5281/zenodo.20175406) is the spine of every WINNIIO
proposal. An appendix row that claims a stage outside these six is malformed —
a typed error, not a silent typo that ships.
"""

from __future__ import annotations

from typing import Literal, get_args

SmileStage = Literal[
    "Reality Emulation",
    "Concurrent Engineering",
    "Collective Intelligence",
    "Contextual Intelligence",
    "Continuous Intelligence",
    "Perpetual Wisdom",
]

SMILE_STAGES: tuple[str, ...] = get_args(SmileStage)


def is_valid_stage(stage: str) -> bool:
    return stage in SMILE_STAGES
