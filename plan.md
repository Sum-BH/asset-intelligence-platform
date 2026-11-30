# plan.md — Asset Intelligence Platform

Authoritative, numbered log of what's been decided, built, and measured.
Negative results and open items belong here, not swept away. See
`.agent-notes/aip_aee_sie_program.md` (gitignored, local) for the full
three-repo program this is one third of.

## §1 — Program context

AIP is one of three independent, standalone repos (AIP / AEE / SIE) that
share a single argument: AIP predicts asset failure, a second repo prices
the maintenance decision under budget, a third audits whether the sensor
readings both depend on can be trusted at all. Zero code coupling between
the three — see `docs/series/SERIES.md`. This file tracks AIP's own
decisions only.

## §2 — Vision module removed

The platform previously included a vision-inspection module
(`m3_vision_inspection`). An audit found it was structurally load-bearing,
not feature-flagged — one of exactly 3 agent tools, an unconditional graph
node, a served API route — so removing it required real edits across the
agent graph, tools, API, two test suites, and several notebooks, not just
deleting a folder. Full rationale and consequences: `docs/adr/004-vision-module-removal.md`.
Practical effect: the platform is six workspace members with a permanent,
intentional `m3` numbering gap (never renumbered); the agent has 2 typed
tools, not 3; nothing describes AIP as multimodal anywhere.

## §3 — Series contracts

Two net-new file contracts let the other two repos read AIP's outputs
without ever importing AIP's code: `aip_risk_export_v1` and
`aip_decision_lineage_v1`, implemented in `shared/aip_core/src/aip_core/contracts.py`.
`sensor_trust` on the lineage contract is a fixed `Literal["unaudited"]`,
deliberately not a computed score — AIP has no way to audit its own
sensors and claiming otherwise would be exactly the overreach the series
argument exists to catch. Shape: `docs/CONTRACTS.md`. Rationale:
`docs/adr/005-series-contracts.md`.

## §4 — Notebook count: 22, not 20

The original scope note said "28 notebooks → 20, cap is 20." Cutting only
the 6 vision notebooks (phase3, NB13–18) gets to 22, not 20, and nothing
specified which 2 non-vision notebooks to additionally cut. Decision
(2026-11-30): accept 22 as the real count (NB01–12, NB19–28). Treating "20"
as an arithmetic slip in the original scoping, not a rule being overridden.

## §5 — `ai4i2020` dropped from the dataset registry

`shared/aip_core/src/aip_core/config.py`'s `DATASETS` registry listed
`ai4i2020` (AI4I 2020 Predictive Maintenance). Dropped (2026-11-30): its
licensing is disputed between its UCI listing (CC BY 4.0) and the author's
own upload (CC BY-NC-SA), and it was never part of the locked two-dataset
ledger AIP actually uses (C-MAPSS, IMS bearings). See `docs/DATA.md`.

## §6 — RAG corpus rewrite: owned by the user, blocks m4 paper claims

`data/corpus/` holds 12 self-authored markdown knowledge-base documents for
the RAG module (m4). Several carry `review_status: DRAFT — rewrite before
publishing` headers. This rewrite is explicitly **not an agent task** — it
is owned by the repo's author, and **no claim about m4's retrieval or
report-generation quality may appear in any paper or publication until the
corpus is rewritten**. This is a standing blocker, not a one-time TODO —
re-check it before every m4-related publication claim.

## §7 — Install and test state (2026-11-30)

All 6 workspace members install cleanly via `uv pip install -e` (never
`uv sync` — see `CLAUDE.md`) into the shared `aip_aee_sie_venv`. Dev tooling
installs via `uv pip install --group dev` (not `-e .`, which fails: the
workspace root isn't itself an installable package — `setuptools` finds
multiple top-level dirs and refuses). `uv run` does not auto-detect a venv
unless it's literally named `.venv`; fixed by exporting
`UV_PROJECT_ENVIRONMENT` in `start.ps1` and at the top of `Makefile`, so
every `make`/`uv run` target targets the shared venv rather than silently
creating its own.

**Pre-commit hook**: passes clean against the full tree, zero Section 4
(banned vocabulary) or I1 (cross-repo coupling) violations.

**Tests**: 24 passed (`shared/aip_core`: 8, `modules/m4_genai_rag`: 10,
`modules/m1_data_engineering/tests/test_kpi.py`: 1,
`modules/m2_signal_intelligence`'s non-duckdb-dependent tests: 5).

**5 test files could not be collected on this machine** —
`m1/tests/test_cmapss.py`, `m2/tests/test_features.py`,
`m2/tests/test_models.py`, `m5/tests/test_agents.py`,
`m6/tests/test_serve.py` — all for the identical, confirmed reason: this
machine's Windows "Application Control" policy blocks the compiled native
extensions in **`duckdb`** and **`ortools`** from loading at all
(`ImportError: DLL load failed ... An Application Control policy has
blocked this file`). Confirmed this is an OS security policy, not a code
defect: every other compiled-extension dependency (`numpy`, `scipy`,
`pandas`, `pyarrow`, `scikit-learn`, `mlflow`, `qdrant_client`) imports
fine. `duckdb` is used directly by `m1` and by `m5`'s `tools.py`
(`query_signals`); `ortools` is used by `m5`'s `scheduler.py`. Per the
program's own honesty rule ("never fake a green check"), this is recorded
as genuinely unverified on this machine, not assumed passing. Resolving it
is the user's call (a Windows Security / Smart App Control setting);
re-running `uv run pytest` afterward is a one-line follow-up, not a
re-architecture.

**Not yet executed on real data**: no notebook has been run end-to-end in
this fresh checkout (nothing in `data/raw/` yet). `NUMBERS.md` is
deliberately empty — nothing is claimed until it's actually measured here.

## §8 — Known discrepancy, not yet fixed

`shared/aip_core/src/aip_core/config.py`'s `cmapss` entry's download URL
(`data.nasa.gov/download/nk8v-ckry/...`) may point at NASA's "C-MAPSS
simulator tool" page rather than the actual run-to-failure dataset page
(identifier `ff5v-kuh6`, confirmed as the correct one during an earlier
dataset-license audit — see `docs/DATA.md`). Not fixed here since it
wasn't verified against the live NASA site in this session and fixing a
download URL on a guess would be worse than leaving it flagged. Check
before relying on `make data`/`aip_data.download`.
