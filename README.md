# Asset Intelligence Platform

Open-source, on-premise industrial asset intelligence stack that closes the
decision loop: **sense → detect → diagnose → explain → prescribe → schedule
→ act → learn** — on affordable hardware, with a human approving every
decision.

> From raw sensor noise to an approved, optimally scheduled work order —
> automatically, explainably, entirely inside the plant's four walls.

## Modules (monorepo)

| # | Package | Scope |
|---|---------|-------|
| 1 | `aip-data` | Ingestion, synthetic generator, DuckDB model, KPIs |
| 2 | `aip-signal` | Features, RUL models, bearing health index, LLM diagnostics |
| 4 | `aip-rag` | Corpus, chunking, retrieval, cited diagnostic reports |
| 5 | `aip-agents` | 2 typed tools, LangGraph human-approval agent, CP-SAT scheduler |
| 6 | `aip-serve` | FastAPI, registry promotion, drift monitoring |

Module 3 is deliberately absent — a vision-inspection module was cut on
scope grounds; the gap is kept and never renumbered. See `plan.md` §2 and
`docs/adr/004-vision-module-removal.md`. Shared code lives in
`shared/aip_core` (config, logging, dataset registry, the two series
contracts this repo emits for a related pair of repos to optionally read).

## Quick start

```bash
# prerequisites: uv (https://docs.astral.sh/uv/)
make setup                    # create the shared venv, install all 6 members
make data                     # download the public datasets into data/raw/
make test                     # run the test suite
make lab                      # JupyterLab (notebook-first workflow)
make nb-exec PHASE=phase1     # execute a phase's notebook chain headlessly
```

Only two datasets are used, both public: NASA C-MAPSS (turbofan
degradation) and NASA IMS (bearing run-to-failure). No proprietary data
anywhere in this project. See `docs/DATA.md` for exact license text at the
primary source.

## What the platform guarantees

These are enforced in code, not documentation:

- **No autonomous approval.** The agent graph is compiled with an interrupt
  before the approval node; no path reaches an approved work order without
  a human decision.
- **No uncited claims.** Every raised action cites a knowledge-base chunk.
  When retrieval coverage is thin the system refuses rather than inventing
  guidance.
- **No silent regressions.** Registry promotion refuses candidates that
  worsen the RUL score; Production promotion requires a written reason.
  Both are logged.
- **No anonymous approvals.** API approval endpoints require an approver
  identity.

## Repository layout

- `modules/` — the authoritative implementation (see `docs/adr/003-notebook-to-module-reconciliation.md`)
- `notebooks/` — 22 executed-as-written notebooks across 4 phases: how the
  platform was built, kept as documentation. Where notebook and module
  logic differ, **modules win**.
- `docs/` — [ADRs](docs/adr/README.md), [contracts](docs/CONTRACTS.md),
  [dataset provenance](docs/DATA.md), [limitations](docs/LIMITATIONS.md),
  [research scaffold](docs/research/), [series argument](docs/series/SERIES.md)

## Development

```bash
make nb-exec PHASE=phase4     # execute a phase's notebook chain headlessly
make test                     # module test suite
make up-full                  # full stack incl. API on :8000
make demo                     # the end-to-end loop demo
```

## Status

**Complete.** Every planned phase is implemented and has been run on real public
data — phases 1, 2, 4 and 5 (phase 3's vision module was cut by design, see
[ADR-004](docs/adr/004-vision-module-removal.md)). That is 22 notebooks, 60 passing
tests, and 15 measured figures in [NUMBERS.md](NUMBERS.md), each carrying the exact
command, commit hash and device that produced it.

Headline measured results, on real C-MAPSS data unless noted:

- best RUL baseline `gradient_boosting` at **RMSE 17.58 cycles** on FD001 via the
  notebook pipeline; the standalone script gives 17.59 on FD001 and 17.14 on FD003
- the 1D-CNN at **RMSE 18.00** — which **does not** beat that baseline. This is a
  corrected result: an earlier unseeded run appeared to win, and the claim was
  withdrawn once a fixed seed showed it was one lucky draw
- hybrid RAG retrieval (BM25 + dense RRF) at **hit@5 = 0.983** over an 18-document
  self-authored corpus, after the original eval set's perfect 1.0 was flagged as
  suspiciously easy by this repo's own stated rule — and then proven so
- the end-to-end loop closing 2 alarms into 2 scheduled work orders in **2.0s**, over
  real DuckDB cycles, the real corpus and a real CP-SAT solve
- the CP-SAT scheduler proving optimality for **50 work orders across 6 technicians in
  10.01s** — labelled `synthetic` in `NUMBERS.md`, because the scheduling problem itself
  is constructed: it proves the solver scales, not that the schedule is good

Read [plan.md](plan.md) for the full decision log. It deliberately records negative
results, withdrawn claims and open questions next to the successes — that record is
the point, not a disclaimer attached to it. Known limitations are stated separately
in [docs/LIMITATIONS.md](docs/LIMITATIONS.md); every RUL figure above is one subset
of one public dataset and is not a general accuracy claim.

The Windows environment issue that previously blocked part of the test suite is
resolved, not outstanding: the affected compiled extensions run under WSL2, where
the full suite passes. See [CLAUDE.md](CLAUDE.md) for the exact setup.
