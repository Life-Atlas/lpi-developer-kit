# Proposal Engine — North Star service

**Opportunity in → proposal out.** Transcripts + client email + roadmap/RFP go in;
a McKinsey-grade, SMILE-framed, tiered proposal set comes out (teaser · 2-pager ·
executive 10p · full · deck · cover email), grounded only in the client's verbatim
words, WINNIIO-branded, with page numbers + contact on every page.

Proven: the VSH / Amberg engagement (sent 22 Jul 2026). Two blind clean-room
reruns from raw sources reproduced the send-quality 2-pager at 23/24 element
parity.

## Components

| Piece | Where | Role |
|---|---|---|
| The engine (Claude Code skill) | [`Life-Atlas/winniio-proposal-skill`](https://github.com/Life-Atlas/winniio-proposal-skill) · local `~/.claude/skills/winniio-proposal/` | SKILL.md operating loop + references (section template, commercial/legal, checklist, machine notes, `stamp_footer.py`, `upload_attachment.py`) |
| Web front door (SPIN questionnaire) | [`web/index.html`](web/index.html) (self-contained, static) | 12 questions, 4 SPIN acts, "I don't know yet" allowed → instant SMILE readiness score + one-page journey teaser (client-side only) + Calendly CTA. Drop into winniio.io as `/readiness` |
| Reference implementation | `OneDrive - Winniio AB/WINNIIO 2026/A Underground Lab/VSH Proposal v2.0/` (+ `Source Files/`) | The full VSH v2.2 set + the four raw sources it derives from |
| Templates | `OneDrive - Winniio AB/Claude Exports/WINNIIO-Engagement-Letter-Template.html`, `WINNIIO-Mutual-NDA-Template.html` | Step 2 of "what happens after yes" |

## How to run

In any Claude Code session: **`proposal for <client>`** + point at the sources
(Fireflies transcript IDs, the client's email, any roadmap/RFP). The skill does
the rest: source preservation → goals-verbatim spine → master → tiers → roast →
consistency sweep on the final PDFs → Outlook draft with attachments (send only
on explicit "send").

## Roadmap (service tiers)

1. **Internal** (live): skill-driven, Nicolas-triggered.
2. **Website** (next): publish `web/index.html` on winniio.io; submissions emailed
   to ceo@winniio.io.
3. **Headless** (later): questionnaire JSON → FastAPI → `claude -p "proposal for
   <lead>"` → draft set lands in OneDrive + Outlook for human review. Humans send.

Per-tenant like the rest of North Star: the corpus (methodology, branding,
commercial defaults) is WINNIIO's today; a client could load their own.
