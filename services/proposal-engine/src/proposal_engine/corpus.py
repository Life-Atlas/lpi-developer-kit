"""The source corpus — the client's verbatim words, and only those.

The winniio-proposal golden rule: "Every client-specific claim traces to a
verbatim source. If it is not traceable, it does not go in." This module is the
mechanical check behind that rule — a claim is grounded only if its quote
appears, verbatim (whitespace-normalized), inside a named source the client
actually produced (transcript, email, RFP).

Whitespace is normalized (transcripts wrap and re-indent); case is preserved
(names, product terms, and the client's exact framing are load-bearing). A
too-short quote is rejected as non-grounding: matching "the" proves nothing.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

# A quote must carry enough signal to be evidence. Tuned low enough to allow a
# short but specific client phrase ("fire us and keep everything"), high enough
# that a stopword or two cannot ground a fabricated claim.
_MIN_QUOTE_CHARS = 12
_MIN_QUOTE_WORDS = 3

_WS = re.compile(r"\s+")


def _normalize(text: str) -> str:
    """Collapse whitespace runs to single spaces and strip. Case preserved."""
    return _WS.sub(" ", text).strip()


@dataclass(frozen=True)
class Source:
    """One verbatim client artifact — a transcript, an email, an RFP."""

    id: str
    kind: str  # "transcript" | "email" | "rfp" | ...
    text: str

    @property
    def normalized(self) -> str:
        return _normalize(self.text)


@dataclass
class SourceCorpus:
    """All verbatim sources for one opportunity, keyed by id."""

    sources: dict[str, Source] = field(default_factory=dict)

    @classmethod
    def from_sources(cls, sources: list[Source]) -> SourceCorpus:
        by_id: dict[str, Source] = {}
        for s in sources:
            if s.id in by_id:
                raise ValueError(f"duplicate source id: {s.id!r}")
            by_id[s.id] = s
        return cls(sources=by_id)

    def has(self, source_id: str) -> bool:
        return source_id in self.sources

    @staticmethod
    def is_substantive(quote: str) -> bool:
        """A quote long/specific enough to count as grounding evidence."""
        norm = _normalize(quote)
        return len(norm) >= _MIN_QUOTE_CHARS and len(norm.split(" ")) >= _MIN_QUOTE_WORDS

    def contains(self, quote: str, source_id: str) -> bool:
        """True iff `quote` appears verbatim (whitespace-normalized) in the
        named source AND is substantive. A short or absent quote is not
        grounding."""
        src = self.sources.get(source_id)
        if src is None or not self.is_substantive(quote):
            return False
        return _normalize(quote) in src.normalized

    def contains_anywhere(self, quote: str) -> str | None:
        """Return the id of the first source containing the quote, else None.
        Used for diagnostics — grounding still requires the row to name the
        correct source explicitly."""
        if not self.is_substantive(quote):
            return None
        needle = _normalize(quote)
        for sid, src in self.sources.items():
            if needle in src.normalized:
                return sid
        return None
