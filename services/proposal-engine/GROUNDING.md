# The grounding contract — `proposal_engine`

The winniio-proposal golden rule — *"every client-specific claim traces to a
verbatim source; if it is not traceable, it does not go in"* — is now a **typed
contract**, not a prose discipline.

`parse_appendix(rows, corpus)` grounds every appendix row against the client's
own words:

| Error | Means |
|---|---|
| `UngroundedClaim` | the row's quote is **not verbatim-present** in the source it names — fabrication is a parse error |
| `MalformedRow` | missing field, wrong type, unknown source id, or a SMILE stage outside the canonical six |

A `GroundedProposal`, if it exists at all, has every row proven grounded.
`to_markdown()` renders the canonical *"what we heard → where it lands → SMILE
stage → source"* appendix table unchanged, so the skill's output is identical.

This is the **NOOA lesson** (typed returns / PredictStrategy — *no model-written
code executed*) that landed in MENTOR's judge (`Life-Atlas/mentor` #22), applied
to the proposal engine: the same shape that made a fabricated axiom a type error
makes a fabricated client claim one.

## Honest boundary (zero-gaslight)

The contract proves a quote is **present**, not that it is **faithfully
represented**. A real fragment recombined to mislead — dropping a negation,
splicing across a clause — still grounds. This limitation is pinned in
`tests/test_boundary.py`. The human roast + final consistency sweep in the skill
remain the backstop for *misquotation*. What the contract kills cold is *pure
invention* (a claim with no verbatim basis at all — the dominant LLM failure).

## Run

```bash
pip install -e ".[dev]"
PYTHONPATH=src pytest            # 26 tests: contract + boundary + api
```

HTTP gate (roadmap tier 3 — the headless door):

```bash
pip install -e ".[api]"
uvicorn proposal_engine.api:app
# POST /appendix/validate  {"sources":[{id,kind,text}], "appendix":[{heard,source_id,lands,smile_stage}]}
#   200 -> {grounded:true, markdown}      422 -> {grounded:false, error_type, detail}
```

## Deliberately not built yet (KISS)

No auth, no persistence, no GraphQL, no A2A, no vector DB. The contract is the
foundation; those arrive with real tenants and a real headless flow, not before.
The generation loop itself stays in the `winniio-proposal` skill — this package
is the **gate that loop must pass** before a proposal ships.
