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

Rebuilding. No figure has been measured on real data in this repo yet —
`NUMBERS.md` is intentionally empty. See `plan.md` for the full, honest
decision log, including one known environment issue currently blocking
part of the test suite on the primary development machine.
