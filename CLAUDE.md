# Asset Intelligence Platform — Agent Brief

> Read this file first, every session. Single source of truth for how to
> work in this repo. Do not modify it without explicit instruction.

---

## What this project is

An open-source, on-premise, time-series-and-text industrial asset
intelligence stack closing the decision loop:

**sense → detect → diagnose → explain → prescribe → schedule → act → learn**

All on affordable hardware, with a human approving every decision. No cloud
lock-in. No proprietary data. Every claim cites evidence.

AIP is one of three independent repos in a portfolio series — see
"Repo visibility and document sync" below and `docs/series/SERIES.md`. AIP
does NOT describe itself as multimodal; a vision-inspection module was cut
(see §2 of `plan.md` and `docs/adr/004-vision-module-removal.md`) and the
platform is now signal processing, prognostics, retrieval, and agentic
decision support only.

---

## Repo layout

```
asset-intelligence-platform/
├── pyproject.toml              # uv workspace root, 6 members
├── Makefile
├── plan.md                     # authoritative decision log
├── shared/aip_core/            # config, paths, logging, dataset registry, series contracts
├── modules/
│   ├── m1_data_engineering/    # aip-data
│   ├── m2_signal_intelligence/ # aip-signal
│   ├── (m3 deliberately cut — vision; gap kept, never renumbered)
│   ├── m4_genai_rag/           # aip-rag
│   ├── m5_agentic_orchestration/ # aip-agents
│   └── m6_mlops_deployment/    # aip-serve
├── notebooks/
│   ├── phase1/   NB01–06  (signal intelligence)
│   ├── phase2/   NB07–12  (GenAI + RAG)
│   ├── phase4/   NB19–24  (agents + optimizer)
│   └── phase5/   NB25–28  (MLOps + deploy)
│   22 notebooks total — not "20" as an earlier scope note said; see
│   plan.md §4 for why that number doesn't apply.
├── data/           # git-ignored except corpus/; never commit downloaded data
├── docs/
│   ├── adr/         # Architecture Decision Records 000–005
│   ├── series/      # SERIES.md, byte-identical across all three repos
│   ├── research/    # outline/paper/claims/experiments/related_work/threats/REPRODUCE
│   ├── CONTRACTS.md, DATA.md, LIMITATIONS.md
├── .agent-notes/    # gitignored, local-only assistant working notes — not
│                    # auto-loaded; a future session should be told to check
│                    # it, especially .agent-notes/PARKING_NOTE.md if one exists
└── deploy/docker/
```

---

## Hardware

| Machine | Role | GPU | RAM |
|---|---|---|---|
| Desktop | Primary compute | RTX 4060 Ti 16GB | 64GB DDR5 |
| ASUS TUF A15 | Secondary / reduced mode | RTX 3050 4GB | 16GB |

Treat GPU as an accelerator, never a requirement — this platform is
CPU/RAM-bound apart from the 1D-CNN (`m2`), which runs acceptably on CPU.
`device = "cuda" if available else "cpu"`; log the device used for any run
recorded as evidence. 16GB VRAM ceiling on desktop, 4GB on the ASUS —
nothing here should need more than 4GB to run in reduced mode.

**Never hardcode an LLM runtime.** No `langchain-ollama`, no `ollama`
import, no provider-specific client anywhere. All LLM calls go through
either a local OpenAI-compatible endpoint or raw HTTP with a deterministic
fallback (see `.env.example`'s `AIP_LLM_*` variables). Model choice is
configuration, never code.

---

## Environment — uv, never `uv sync`

This repo shares one venv (`aip_aee_sie_venv/`, lives here) with
`asset-economics-engine` and `sensor-integrity-engine`, reached from those
repos by relative path. **Build and maintain it with `uv pip install -e`,
never `uv sync`** — `uv sync` would prune the other two repos' installed
packages from the shared environment every time it ran.

```powershell
uv venv aip_aee_sie_venv                      # ONE-TIME: creates the venv -- skip if it already exists
.\start.ps1                                   # activates the shared venv
uv pip install -e shared/aip_core
uv pip install -e modules/m1_data_engineering
uv pip install -e modules/m2_signal_intelligence
uv pip install -e modules/m4_genai_rag
uv pip install -e modules/m5_agentic_orchestration
uv pip install -e modules/m6_mlops_deployment      # depends on aip-core + aip-agents, install last
uv pip install --group dev                         # pytest, ruff, jupytext, etc.
```

(`make setup` runs this exact sequence.) **`uv run` does not auto-detect a
venv unless it's literally named `.venv`** — without `UV_PROJECT_ENVIRONMENT`
set (which `start.ps1` and the `Makefile` both export), every `uv run`/
`uv pip install` call would silently create its own separate `.venv`
instead of using the shared one. If you ever see a stray `.venv/` folder
appear, that's this problem recurring — delete it and check the env var is
actually set in your shell.

```powershell
uv run pytest -p no:langsmith_plugin     # see note below on this flag
uv run ruff check . --fix
make nb-exec PHASE=phase1                # execute a notebook chain headlessly
```

**`-p no:langsmith_plugin` is currently required** to run pytest at all —
`langgraph`'s transitive `langsmith` dependency registers a pytest plugin
(`langsmith_plugin`, not `langsmith` — check the real entry-point name with
`python -c "import importlib.metadata as m; [print(e.name) for e in m.entry_points(group='pytest11')]"`
if this ever changes) whose own dependency (`uuid_utils`) has a compiled
extension that this machine's Windows Application Control policy blocks.
We don't use LangSmith's test-tracing features, so disabling just this
plugin is the correct fix, not a workaround.

---

## Resolving the duckdb/ortools block (Windows Smart App Control)

On a machine with **Smart App Control** on (check:
`Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\CI\Policy"
-Name "VerifiedAndReputablePolicyState"` — `1` means on/enforced),
`duckdb` and `ortools`'s compiled extensions fail to load with
`ImportError: DLL load failed ... An Application Control policy has
blocked this file`. Confirmed via the `Microsoft-Windows-CodeIntegrity/
Operational` event log (IDs 3033/3077) to be Smart App Control rejecting
unsigned native extensions — not a code defect, and not fixable per-file
(Smart App Control has no allowlist mechanism; turning it off entirely is
a one-way door requiring a Windows reinstall to undo). **Decision: don't
disable it.** Instead, run the affected tests inside WSL2, where this
Windows kernel-level policy doesn't apply at all:

```powershell
wsl -d Ubuntu                                    # one-time: already installed
```
```bash
# inside WSL, one-time setup
curl -LsSf https://astral.sh/uv/install.sh | sh
~/.local/bin/uv python install 3.11
~/.local/bin/uv venv --python 3.11 ~/venvs/aip_wsl_venv
source ~/venvs/aip_wsl_venv/bin/activate
cd /mnt/o/my_workspace/projects/asset-intelligence-platform
uv pip install -e shared/aip_core -e modules/m1_data_engineering \
  -e modules/m2_signal_intelligence -e modules/m4_genai_rag \
  -e modules/m5_agentic_orchestration -e modules/m6_mlops_deployment
uv pip install --group dev
```

The venv lives on WSL's own native filesystem (fast for the many small
package files); the editable installs point back at the single canonical
source tree on the Windows drive via `/mnt/o/...` — there is no second
copy of the code, no drift risk, just a second place to run it from. Once
set up, re-run:

```bash
source ~/venvs/aip_wsl_venv/bin/activate
cd /mnt/o/my_workspace/projects/asset-intelligence-platform
python3 -m pytest -p no:langsmith_plugin
```

Full suite as of 2026-11-30: **60 passed, 0 failed, 0 errors** on this
path. This was never checked on the ASUS laptop — Smart App Control's
enforcement state is per-machine, so verify it there before assuming the
same split applies.

---

## Standing rules — never break these

1. **Nothing is done** without: green test run (or an honestly documented
   reason it couldn't run) + updated `plan.md` entry + note in `NUMBERS.md`
   if a figure was actually measured.
2. **No proprietary data.** Public datasets (C-MAPSS, IMS bearings — see
   `docs/DATA.md`), synthetic data, self-authored knowledge only.
3. **All tests must pass** (or have a documented, non-code reason they
   can't run on this machine) before any commit.
4. **Ruff must be clean** before any commit.
5. **Paths via `aip_core.paths`** — never hardcode `C:\`/`O:\` paths in code.
6. **MLflow on laptop/reduced mode:** SQLite fallback —
   `sqlite:///data/processed/mlflow_local.db`.
7. **Scope guardrail:** work only on the current phase. Don't add
   future-phase dependencies.
8. **Generic vocabulary only.** No employer names, no terms from the
   banned list in `scripts/check_vocab.py` anywhere in code, docs,
   comments, or commit messages. The pre-commit hook
   (`.githooks/pre-commit` → `scripts/check_vocab.py`) enforces this
   automatically — bare "gate"/"stand" are deliberately excluded from the
   automated check (both are in load-bearing generic MLOps use here —
   "quality gate," "approval gate" — not the hook's business) but stay a
   human-review item for their non-generic (industry-specific) senses.
9. **`sensor_trust` is always the literal string `"unaudited"`** on
   `aip_decision_lineage_v1` — never compute it, never override the
   default. See `docs/adr/005-series-contracts.md` for why.

---

## Repo visibility and document sync

While this repo stays **private** on GitHub, every file needed to resume
work on either the desktop or the ASUS laptop gets committed and pushed:
`CLAUDE.md`, `plan.md`, `SESSION_LOG.md`, `docs/adr/`, `docs/CONTRACTS.md`,
all of `docs/`, `pyproject.toml`, `uv.lock`, all source, and the jupytext
`.py` notebook twins. Still excluded, unchanged: `data/` (re-fetchable via
`docs/DATA.md`), the shared venv, `mlruns/`, `.ipynb` files (the `.py` twin
is the source of truth; `.ipynb` is generated locally on demand), and
`.agent-notes/` (gitignored, machine-local working notes — check it if one
exists, it isn't auto-loaded by anything).

This is visibility-conditional, not permanent: when this repo goes
**public**, the repo owner intends to revisit which of these documents
stay. `CLAUDE.md` and similar agent-operating briefs are candidates for
pruning at that point; `plan.md` is not — it's a permanent asset precisely
because it records negative results and open questions honestly, which is
itself part of the project's credibility. That removal call belongs to the
repo owner at the public-transition point, not to be made preemptively now.

---

## When something breaks — debug order

1. Check `uv pip install -e <module>` ran successfully for every member
   (never `uv sync`).
2. Check the known environment blocker above before assuming a test
   failure is a real regression.
3. Check `uv run pytest -p no:langsmith_plugin` for which specific test
   fails and why.
4. Check `uv run ruff check .` for lint errors.
5. Check `aip_core.paths` resolves correctly:
   `uv run python -c "from aip_core import paths; print(paths.root)"`.
6. If the pre-commit hook rejects a commit, read its output literally — it
   names the exact file, line, and term.
