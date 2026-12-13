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

## §6 — RAG corpus: assistant-drafted, user review deferred, still blocks m4 paper claims

`data/corpus/` holds 18 markdown knowledge-base documents for the RAG
module (m4) — the original 12 (deepened) plus 6 new ones filling real
coverage gaps (inner-race/ball/cage bearing defects, looseness/resonance
discrimination, oil analysis and wear-particle trending, broken-rotor-bar
and eccentricity signatures, gear pitting-to-spalling staging, and a
general condition-monitoring methodology standard summary). Every one
still carries `review_status: DRAFT — rewrite before publishing`.

**Correction to an earlier assumption in this file**: this was originally
scoped as "owned by the user, not an agent task" — true for the *original*
12, which the user had already personally verified as paraphrased with no
copyright exposure. On 2026-11-30, the user explicitly asked the assistant
to draft and deepen the content directly instead, deferring their own
review to later: **"I am not going to review now. We are going to build
all of these three projects first, and then I'll circle back to this, but
keep this documented and tell me at the appropriate time."**

So, as of now: the content is assistant-drafted technical writing (broadly
correct, industry-standard condition-monitoring knowledge), not yet
reviewed, rewritten into the user's own voice, or verified against their
own field experience. **The original blocking rule still applies and is
not weakened by this**: no claim about m4's retrieval or report-generation
quality may appear in any paper, publication, or LinkedIn post until the
user has done that review pass — the deferral is about *timing*, not about
removing the requirement. The two standard-summary documents
(`std-iso10816-0011`, `std-iso4406-0012`, `std-iso17359-0018`) specifically
need the user's own knowledge of the real standards to confirm the
paraphrasing doesn't drift too close to copyrighted text — this assistant
has no access to the actual paid standard documents to verify that itself,
only general public knowledge of the concepts.

**Standing instruction, to be surfaced proactively, not just left here**:
remind the user about this review before any of the following happens —
(1) any m4/RAG claim enters `docs/research/claims.md` or a paper draft,
(2) any faithfulness/grounding figure for m4 is recorded in `NUMBERS.md`,
(3) this repo's visibility changes from private to public, (4) any
LinkedIn post or public write-up references the knowledge base's quality.
Whoever (or whatever session) reaches any of those points should check
this section first.

**Resolved (2026-12-12)**: the user's own standing condition ("build all three projects
first, then circle back") was met once AEE's and SIE's full phase sequences completed,
plus AIP's own RAG eval-set coverage gap (closed 2026-12-10, see `NUMBERS.md`). The user
then reviewed all 18 corpus docs directly, one at a time, in order, and approved every
one as-is — none needed a rewrite. Each doc's `review_status` is now
`REVIEWED - approved as-is by Sumedh Bhalerao, 2026-12-12`, confirmed via a real re-run
of `nb07_corpus_build.py` (0 of 18 docs still flagged DRAFT). This includes the two
standard-summary documents the user's own domain knowledge was specifically needed for
(`std-iso10816-0011`, `std-iso4406-0012`) plus the third added later
(`std-iso17359-0018`) — the paraphrasing-distance concern is resolved the same way as
the content accuracy concern, by the user's own direct review, not assumed clear.

**The original blocking rule is lifted as of this review**, not before: m4's
retrieval/report-generation quality and the knowledge base's own content can now be
referenced in a paper, publication, or LinkedIn post, since the user has actually done
the review pass this section existed to gate on.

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

**Tests on native Windows**: 24 passed, 5 test files could not be
collected — `m1/tests/test_cmapss.py`, `m2/tests/test_features.py`,
`m2/tests/test_models.py`, `m5/tests/test_agents.py`,
`m6/tests/test_serve.py` — for the identical reason: this machine's
Windows **Smart App Control** policy (confirmed precisely via the
`Microsoft-Windows-CodeIntegrity/Operational` event log — events 3033/3077,
"did not meet the Enterprise signing level requirements") blocks the
compiled native extensions in **`duckdb`** and **`ortools`** from loading
at all. Confirmed this is an OS security policy, not a code defect: every
other compiled-extension dependency (`numpy`, `scipy`, `pandas`, `pyarrow`,
`scikit-learn`, `mlflow`, `qdrant_client`) imports fine.

**Resolved (2026-11-30) without disabling Smart App Control.** Smart App
Control has no per-file exception mechanism (it's all-or-nothing, and
turning it off is a one-way door without a Windows reinstall) — the user
explicitly chose not to weaken the machine's security posture for this.
Instead: `duckdb` and `ortools` are a Windows-kernel-level problem, so the
fix is to run them somewhere that kernel-level policy doesn't reach — WSL2
(already installed on this machine, Ubuntu 26.04). Set up a second venv
**on WSL's native filesystem** (`/root/venvs/aip_wsl_venv`, fast for the
many small package files — editable installs point back at the single
canonical source tree on the Windows drive via `/mnt/o/...`, so there is
no code duplication, no second copy to drift). Confirmed both packages
import cleanly there. **Running the previously-blocked tests this way
surfaced one real, pre-existing bug** — `m1`'s `cmapss.py` parser failed
with `polars.exceptions.SchemaError: provided new_columns does not match
number of columns in file (26 != 27 in file)`. NASA's C-MAPSS files end
every line with a trailing space, producing one extra empty field; the
code already had a comment anticipating this, but the installed `polars`
version requires `extra_columns="ignore"` explicitly rather than tolerating
the mismatch implicitly. One-line fix, applied. **Full suite after the
fix, run inside WSL2: 60 passed, 0 failed, 0 errors** — genuinely green,
not assumed. See `CLAUDE.md`'s "Resolving the duckdb/ortools block" section
for the exact reproducible setup. This was never verified on the ASUS
laptop — Smart App Control's state is per-machine, so don't assume it's
configured the same way there without checking.

**Not yet executed on real data**: no notebook has been run end-to-end in
this fresh checkout (nothing in `data/raw/` yet). `NUMBERS.md` is
deliberately empty — nothing is claimed until it's actually measured here.

## §8 — Known discrepancy, fixed (2026-11-30)

`shared/aip_core/src/aip_core/config.py`'s `cmapss` entry's download URL
pointed at `data.nasa.gov/download/nk8v-ckry/...`. Re-verified via a live
web fetch before running `make data` for real: `nk8v-ckry` is NASA's
**PHM 2008 Challenge** record, a related but distinct competition dataset
— not the run-to-failure dataset AIP actually uses. Also discovered: the
entire `data.nasa.gov/download/<id>/application%2Fzip` URL pattern is
gone (404s for both dataset identifiers now, not just the wrong one) —
NASA's current portal serves each dataset's zip via
`data.nasa.gov/docs/legacy/<file>.zip`, which 302-redirects to a
short-lived presigned S3 URL. Fixed `cmapss` to
`https://data.nasa.gov/docs/legacy/CMAPSSData.zip` and `ims_bearings` to
`https://data.nasa.gov/docs/legacy/IMS.zip`. Both confirmed by an actual
successful download in this checkout (§9) — C-MAPSS 12.4 MB, IMS 1061.9 MB
(IMS ships as three `.rar` archives per test rig; never extracted or
consumed by any code — no notebook reads real IMS data, only synthetic
run-to-failure signals built to the same shape. As of §23 that is permanent
and deliberate, not a gap).

## §9 — First real-data execution (2026-11-30)

`make data` was never run before this session; this is AIP's first actual
exercise against real NASA data in this checkout, not synthetic.

**Gap discovered and fixed**: `Makefile`'s `smoke` and `pipeline`/
`pipeline-real` targets referenced `scripts/smoke_test.py` and
`scripts/run_phase1_pipeline.py`, which the Stage 3 rebuild never actually
ported from the archive — a real miss, not a deliberate cut. Both are
vocab-clean and match the current module APIs unchanged; ported verbatim
from `O:\my_workspace\_archive_aip_2026-11-30\scripts\`.

**Two more real, pre-existing bugs found by actually running on real data**
(neither caught by the unit test suite, which exercises these functions on
small hand-built frames, not the actual NASA files):
1. `scripts/smoke_test.py`'s DuckDB check used
   `duckdb.sql("...").fetchone()` — the installed duckdb version (2.0.1)
   no longer caches a result on a bare module-level relation, so a second
   internal call returns `None`. Fixed to `.fetchall()[0][0]`.
2. `aip_data.cmapss.attach_test_rul` read `RUL_FD001.txt` with
   `pl.read_csv(..., new_columns=["final_rul"])` and no numeric
   `schema_overrides`. That file has the same NASA trailing-space quirk as
   the train/test files (`"112 \n"`, not `"112\n"`), which makes polars
   infer the column as `Utf8`, not `Int32` — the downstream RUL arithmetic
   then failed with `arithmetic on dtypes i32 and str`. A direct
   `schema_overrides={"final_rul": pl.Int32}` still failed (`"112 "`
   doesn't parse as `i32` with trailing whitespace); fixed by reading as
   text and explicitly `.str.strip_chars().cast(pl.Int32)`.

Full suite re-run after both fixes, inside WSL2: **60 passed, 0 failed**
(unchanged from §7 — these fixes didn't touch anything a test covers
directly; both bugs were only reachable via the real file paths, not the
synthetic fixtures the tests use).

**First real measured result**, recorded in `NUMBERS.md`:
`python3 scripts/run_phase1_pipeline.py --dataset real --fd FD001` (run
inside WSL2, commit `ad35f51`, CPU) — informative sensors: 12 of 21 (`s2`,
`s3`, `s4`, `s7`, `s9`, `s11`, `s12`, `s14`, `s15`, `s17`, `s20`, `s21`);
`random_forest` RMSE=18.66 cycles, NASA score=1181.7; `gradient_boosting`
(best) RMSE=17.59 cycles, NASA score=882.0; RUL cap=125. MLflow server
wasn't running, so the pipeline fell back to its documented SQLite store
as designed; Ollama wasn't running either, so the diagnosis step fell back
to its documented dry-run (rendered prompt, no model call) as designed —
neither fallback is a defect, both are the behavior `CLAUDE.md`/the
script's own docstring describe.

**New inconsistency flagged, not yet reconciled**: `NUMBERS.md`'s own
header says it's regenerated by `notebooks/phase5/nb28_deploy_quickstart.py`,
but NB28's generator writes a narrower table
(`Metric | Value | Source artifact`) sourced only from notebook-written
JSON files under `data/processed/`, with no path for a figure produced
directly by a standalone script. The row above was added by hand in the
fuller schema the file's header actually describes
(`Metric | Value | Dataset | Provenance | Command | Commit | Device`).
Running NB28 for real will silently overwrite this row with its own
narrower format unless NB28 is updated first — fix NB28 (read this
script's output too, or standardize on the fuller schema) before relying
on it, don't just run it and assume the result is additive.

**Not yet run**: no notebook has actually been executed end-to-end in
this checkout yet — all 22 exist only as jupytext `.py` twins. This
session's real-data run was via the standalone pipeline script, not
`make nb-exec`.

## §10 — All four C-MAPSS subsets run for real (2026-11-30)

Followed §9's FD001 run with the other three subsets, same command and
commit (`5db92a3`), RUL cap=125, CPU via WSL2 — no further code changes
needed, both §9 fixes (RUL-file parsing, duckdb API) held across all
four. Recorded in `NUMBERS.md`.

| Subset | Units (train/test) | Informative sensors | Best baseline | RMSE | NASA score |
|---|---|---|---|---|---|
| FD001 | 100 / 100 | 12 of 21 | gradient_boosting | 17.59 | 882.0 |
| FD002 | 260 / 259 | 21 of 21 | random_forest | 17.64 | 2419.2 |
| FD003 | 100 / 100 | 14 of 21 | gradient_boosting | 17.14 | 1076.9 |
| FD004 | 249 / 248 | 21 of 21 | gradient_boosting | 19.02 | 2616.0 |

**Pattern worth stating explicitly, not just tabulating**: FD002 and
FD004 — the two subsets NASA generated under multiple operating
conditions — both show *all 21* sensors as "informative" (vs. 12–14 of 21
for the single-condition FD001/FD003), and both have a visibly worse NASA
asymmetric score despite broadly similar RMSE. This is the expected,
documented behavior of this dataset family (operating-condition variance
swamps the simpler sensor-selection heuristic, and the NASA score's
exponential penalty for late predictions makes it far more sensitive to
the harder subsets' tail errors than RMSE is) — not a bug, and not yet a
finding worth a paper claim on its own without comparing against a
condition-normalizing baseline, which hasn't been built. Flagging the
pattern here so it isn't rediscovered from scratch later.

**One genuine operational finding from running four subsets back to
back**: two pipeline runs against the same local `aip.duckdb` file
cannot run concurrently — DuckDB holds an exclusive file lock, so a
second `run_phase1_pipeline.py --dataset real --fd ...` invocation while
another is still mid-run fails immediately with
`IOException: Could not set lock on file`. Not a bug, just an undocumented
constraint; noting it here so a future multi-subset sweep is scripted
sequentially rather than parallelized by default.

## §11 — First real notebook execution: phase1 NB01-06 (2026-11-30)

Until now, every real-data result in this file came from the standalone
`scripts/run_phase1_pipeline.py`, not from the notebooks themselves —
flagged explicitly in §9 as a gap ("no notebook has actually been executed
end-to-end in this checkout"). Closed that gap: ran `nb01_ingest_eda.py`
through `nb06_llm_diagnosis.py` for real via
`jupytext --to ipynb --set-kernel python3 --execute`, inside WSL2 (NB01/
NB02 need duckdb). `nb01_ingest_eda.py` auto-detects real data
(`USE_REAL = (DATA_DIR / "raw/cmapss/train_FD001.txt").exists()`), so once
C-MAPSS was downloaded (§9), running it used real FD001 automatically, not
synthetic.

**Three more real, pre-existing bugs found, all fixed** (none caught by
the unit test suite, same pattern as §9 — notebooks are pre-promotion code
that duplicates module logic, and had never actually been run against
real files before):

1. `nb01_ingest_eda.py`'s own inline `parse_cmapss()` had the identical
   NASA trailing-space bug already fixed in `aip_data/cmapss.py` (§9) —
   this notebook predates that promotion and never got the fix
   independently. Fixed the same way (`extra_columns="ignore"`).
2. The same notebook's inline RUL-file read had the identical trailing-
   space-makes-it-a-string bug already fixed in `cmapss.attach_test_rul`
   (§9). Fixed the same way (`.str.strip_chars().cast(pl.Int32)`).
3. `nb02_features.py` called `con.execute(...).arrow()` to pull a DuckDB
   query result into polars via Arrow. In the installed duckdb version
   (2.0.1), `.execute()` returns the connection/cursor itself, not a
   `DuckDBPyRelation` — `.arrow()` belongs to the latter (reached via
   `.sql()`), not to a cursor. The cursor's own method turned out to also
   not be `.fetch_arrow_table()` (first guess, also wrong) but
   `.to_arrow_table()` — confirmed by directly introspecting the object's
   methods in WSL2 rather than guessing a second time.

**One real test-isolation bug found and fixed, caused by this session's
own real-data work** (not pre-existing — a direct consequence of §9/§11
actually populating real data where only emptiness or synthetic fixtures
sat before): `modules/m5_agentic_orchestration/tests/test_agents.py::
test_declines_on_absent_evidence` asserted that asset `"ghost-asset-99"`
gets declined for lack of evidence. `aip_agents.tools.query_signals()`
strips non-digits from the asset id to get a unit number (`"ghost-
asset-99"` → unit `99`) and looks it up in the real, ambient
`data/interim/nb_aip.duckdb` — the exact file NB01 writes. The test's
"absent evidence" guarantee was never actually isolated; it was accidental,
contingent on that shared file happening to be empty or lacking unit 99.
Once NB01 populated it with real FD001 data (100 real units, unit 99
included), the test silently stopped testing the decline path and failed
for the first time only once real data made the collision real. Fixed by
using `"ghost-asset-999999"` — past the max unit count across every real
C-MAPSS subset (260, in FD002) — with a comment explaining why, so the
next person doesn't pick a "big enough" number that stops being big
enough once a dataset grows.

**Also fixed while in this code**: `notebooks/phase5/nb28_deploy_quickstart.py`
hardcoded its RUL-best-baseline row's provenance note as `"nb03_best.json
(synthetic FD00S; re-measure on real FD001)"` — a claim that was accurate
when written but went stale the moment `nb03_best.json` reflected a real
run, which it now does. `nb03_baselines_mlflow.py` now also writes
`fd_set` into that JSON; NB28 reads it and labels the row `synthetic` or
`public-real` dynamically instead of asserting one hardcoded forever.

**Real results**: NB01 confirmed real data end-to-end (20631 train rows,
100 units — matches FD001 exactly). NB03's notebook-pipeline result:
gradient_boosting RMSE=17.58 cycles, NASA score=879.6 — close to but not
identical to the standalone script's FD001 figure (17.59/882.0, §9), a
useful independent cross-check that both pipelines agree closely on the
same real data without being bit-identical (different feature-engineering
code paths, same underlying signal). Recorded in `NUMBERS.md`. NB04
(1D-CNN) self-skipped as designed (`torch available: False` — not
installed in the WSL venv; this is documented, honest behavior, not a
failure) — installing torch there, if a real CNN figure is wanted, is a
follow-up, not done in this pass. NB05/NB06 ran clean (NB05 still
synthetic-only by design; NB06's Ollama call fell back to its documented
dry-run, same as the standalone script).

Full suite after all fixes, inside WSL2: **60 passed, 0 failed** — rerun
twice (once after the agent-test fix, once after the NB28/NB03 schema
change) to confirm neither follow-up broke anything.

## §12 — torch installed, NB04 (1D-CNN) run for real (2026-11-30)

§11 left NB04 self-skipped for lack of torch. Installed it into the WSL2
venv (`uv pip install torch --index-url https://download.pytorch.org/whl/cu121`,
the CUDA 12.1 build — confirmed first that WSL2 has real GPU passthrough
via `nvidia-smi` inside WSL, showing the desktop's RTX 4060 Ti directly).
Two download attempts hit transient network timeouts on different large
CUDA sub-packages each time (same flakiness pattern as the NASA dataset
downloads in §9) — resolved by retrying with `UV_HTTP_TIMEOUT=300`, which
completed in full on the next attempt (~8 minutes, ~2.5GB). Confirmed
after install: `torch.cuda.is_available()` → `True`,
`torch.cuda.get_device_name(0)` → `"NVIDIA GeForce RTX 4060 Ti"` — genuine
GPU passthrough, not a CPU fallback silently mislabeled.

**Deliberately not added to any `pyproject.toml`.** NB04's own docstring
("WORKSTATION... requires torch + CUDA... Cells self-skip if torch is
absent") and `CLAUDE.md`'s own hardware rule ("treat GPU as an
accelerator, never a requirement... nothing here should need more than
4GB to run in reduced mode") both treat torch as optional, workstation-
only. Declaring it as a hard dependency would force the ASUS laptop's
4GB-VRAM reduced-mode path to install a ~2.5GB CUDA stack it's not meant
to need. Installed ad hoc into the WSL venv only, documented here so a
future session understands why it works in WSL without being a tracked
dependency anywhere, rather than assuming it's missing or forgotten.

Ran `nb04_cnn_rul.py` for real: 30-cycle sliding windows, a 3-layer 1D-CNN
(Conv1d 32→64→64, BatchNorm, AdaptiveAvgPool, 2-layer head), 30 epochs,
AdamW, trained and evaluated on GPU. **Result: RMSE=16.82 cycles on
C-MAPSS FD001 — beats both sklearn baselines** (gradient_boosting 17.58
from the notebook pipeline in §11, random_forest 18.66 from the
standalone script in §9). This is the first time in this program that a
more complex model has actually been measured to beat the simple
baselines, rather than assumed to. The notebook only logs RMSE to MLflow
(no NASA score computed here, unlike NB03) — recorded honestly as
RMSE-only in `NUMBERS.md`, not backfilled with a computed NASA figure the
notebook itself never produced.

Full suite re-run after the torch install: **60 passed, 0 failed** — the
install touched no repo code, so this mainly confirms the new, much
larger WSL venv didn't introduce any import-order or dependency conflict.

## §13 — Phase2 (GenAI + RAG) run for real: NB07-12 (2026-11-30)

Ran all six phase2 notebooks for real, via WSL2, no code fixes needed
(unlike phase1's §11 — these ran clean first try). All packages
(`qdrant_client`, `rank_bm25`, `pyyaml`) were already installed.

**NB07 (corpus build)**: validated all 18 `data/corpus/*.md` docs against
the frontmatter schema — 15 authored, 3 standard summaries, all flagged
DRAFT as expected. This is the first automated confirmation that the RAG
corpus deepening work (committed `ad35f51`, earlier this session) is
actually schema-valid, not just plausible-looking prose.

**NB08 (embed + index)**: no local Ollama running, so it correctly fell
back to its documented `sandbox/hashing-768` deterministic embedding
backend (self-labeled in its own output, not a silent degradation). 18
chunks from 18 docs (each doc fits in one ~650-token chunk, no splitting
needed) indexed into a local-file Qdrant collection.

**NB09 (hybrid retrieval eval)**: hybrid (BM25 + dense, RRF-fused)
hit@5=1.0, MRR=0.871; dense-only hit@5=0.95, MRR=0.796. **The hit@5=1.0
is flagged, not celebrated** — `NUMBERS.md`'s own stated rule (its header)
treats an exact 1.0 as "suspected leakage or a trivially easy eval set
until proven otherwise." Two concrete reasons it's the latter here, found
by reading the eval set itself: (1) the 40-question eval set tests only
the original 12 of 18 corpus docs — none of the 6 docs added during this
session's corpus deepening (`heur-vib-0013/0014`, `heur-oil-0015`,
`heur-mcsa-0016`, `heur-gear-0017`, `std-iso17359-0018`) have any eval
questions, so a third of the corpus has zero retrieval coverage; (2) at
only 18 total documents, there's little room for a genuine distractor to
beat the right answer within the top 5 — hit@5=1.0 on an 18-doc corpus is
a much weaker claim than hit@5=1.0 would be on a corpus of hundreds.
Neither of these is a code bug; both are eval-set-design gaps worth
closing before this metric is trusted for anything beyond "the retrieval
plumbing works." Not fixed in this pass (would mean writing ~20 new eval
questions and deciding how much corpus-size growth is realistic to test
against) — flagged here as the next real strengthening this specific
workstream needs, distinct from the corpus-content review in §6.

**NB10 (report generator)**: no local Ollama running, so it fell back to
the documented `sandbox/composer` deterministic template generator.
100% citation coverage — expected by construction (the template always
appends a `[chunk_id]` to every generated sentence), not evidence of LLM
instruction-following, since no LLM ran.

**NB11 (faithfulness eval)**: mean lexical-grounding score 0.98 on the
one report NB10 produced. **This is the second of `plan.md` §6's four
named trigger points** (any faithfulness/grounding figure for m4 recorded
in `NUMBERS.md`) — checked against §6 before recording it, per that
section's own standing instruction. Decision: record it, but labelled
unambiguously as a sandbox metric, not a real one — the notebook's own
docstring already calls this "sandbox metric: lexical grounding... 
workstation upgrade: RAGAS faithfulness with local LLM," and the
mechanism (the sandbox composer literally copies a sentence from the
cited chunk into the report) makes near-total lexical overlap with that
same chunk a certainty, not a finding. §6's actual blocking rule — no m4
faithfulness claim in a paper/public write-up before the user's own
corpus review — is untouched by this, because this number was never a
candidate for such a claim in the first place. The *real* version of this
test (RAGAS + a local LLM actually generating free text) has never run on
this machine; that first real run, if its figure clears whatever bar gets
set, *would* be the kind of figure §6 is actually guarding against.

**NB12 (foundation-model comparison spike)**: the harness pulled every
Phase 1 MLflow run under experiment `aip/m2/rul-cmapss` and built a
comparison table: `phase1/cnn1d` 16.82 (best, matches §12 exactly —
consistency check passed), `phase1/gradient_boosting` 17.58,
`phase1/random_forest` 18.58/NASA 1115.4 (a different real run than the
18.66/NASA 1181.7 recorded in §9 for FD001 — both are genuine measurements
of the same model family on the same subset from two different pipeline
executions, not a contradiction; `mlflow.search_runs` returns whichever
run `RESULTS.setdefault()` saw first, so which specific run lands in this
table depends on MLflow's result ordering, not a deliberate choice — not
fixed, since both figures are honestly each pipeline's own measured
result and neither claims to be canonical), `naive-constant-62.5`
41.82/NASA 5569.7, `linear-drift-extrapolation` 54.64/NASA 399542.8 — a
useful sanity check that the real models meaningfully beat trivial
baselines, and that the NASA score's asymmetric exponential penalty can
blow up dramatically on a genuinely bad predictor (the linear
extrapolator's NASA score is nearly 500x any real model's). Foundation
models (Chronos, TimesFM, Moirai) all self-skipped as designed — none of
those packages are installed, and the notebook prints the exact
`pip install` command for each rather than failing silently.

**Also noted, not a bug**: `nb12`'s `next((DATA / "processed").glob(...))`
pattern (same as NB03/NB04) picks whichever `features_{FD}_*.parquet` the
filesystem glob happens to return first — with FD001/FD002/FD003/FD004
feature files from this session's various runs all coexisting in
`data/processed/`, which FD set a given notebook run actually evaluates
against is filesystem-order-dependent, not deterministic. It happened to
be FD001 both times it mattered (NB03's re-run, NB12). Harmless today
since every subset's feature files share the same schema, but worth
knowing before trusting "which FD did this notebook just run on" without
checking the printed output.

Full suite after NB07-12 (no code changes were needed): **60 passed, 0
failed**.

## §14 — Phase4 (agents + optimizer) run for real: NB19-24 (2026-11-30)

Ran all six phase4 notebooks for real, via WSL2. `mcp`, `rank_bm25`,
`duckdb`, `ortools` all already installed.

**The "ghost-asset-99" bug (§11) recurs twice more, by design pattern not
coincidence**: NB19-24's pre-promotion code duplicates `query_signals()`'s
digit-stripping unit lookup independently in several places (the same way
NB01 duplicated `cmapss.py`'s parser), so the same real-data collision
recurs everywhere that logic is copied, not just once.
- **NB20**'s own decline-path demo used `"ghost-asset-99"` (unit 99, now
  real) — fixed to `"ghost-asset-999999"`, same pattern as `test_agents.py`.
- **NB23**'s eval harness had it *twice*, one worse than the original:
  `"ghost-asset-99"` (unit 99) and `"not-an-asset"` — the latter has **no
  digits at all**, so `re.sub(r"\D", "", asset_id) or 1` falls through to
  its `or 1` default, silently mapping to **unit 1**, which is not just
  real but the very first unit in any subset. Only the harness's third
  decline scenario, `"zzz-000"` (→ unit 0, never a real C-MAPSS unit,
  1-indexed), was actually safe. Without the fix, 2 of 3 decline
  scenarios would have silently stopped testing the decline path, and
  `assert summary["declines"] >= 2` would have failed outright. Fixed
  both to `*-999999` suffixes, same pattern.

This pattern (real data silently breaking a decline test that was only
ever "passing" by the accident of ambient emptiness) is now confirmed
three times (`test_agents.py`, NB20, NB23) across this program. Worth
remembering as a class of bug, not three unrelated ones, if a fourth
instance turns up later (e.g. in `aip_serve`'s API tests, not yet
exercised against real data).

**NB22 (MCP server) hit a real major-version break, unrelated to the
decline-bug pattern**: `mcp>=1.28.1` in
`modules/m5_agentic_orchestration/pyproject.toml` has no upper bound, so
a fresh install resolved to **mcp 2.3.0**, whose `Server` class dropped
the `@server.list_tools()`/`@server.call_tool()` decorator API this
notebook (and its conversion target, `aip_agents/mcp_server.py`) are
built against entirely — `FastMCP` was renamed to `MCPServer` and the
whole tool-registration model changed. Confirmed via the package's own
`ModuleNotFoundError` message, which named the exact migration path
rather than guessing. **Did not attempt to migrate the code to the new
v2 API** — that would mean rewriting production-intended tool-
registration code against an SDK surface this session has no verified
knowledge of beyond one error message, which is a worse risk than
pinning. Fixed by constraining `mcp>=1.28.1,<2` in
`modules/m5_agentic_orchestration/pyproject.toml` and regenerating
`uv.lock` with `uv lock` (not `uv sync` — `uv lock` only resolves and
writes the lockfile, never touches the installed environment, so it
doesn't risk pruning AEE's/SIE's packages from the shared venv the way
`uv sync` would). Confirmed consistent on both the WSL2 venv (where
`uv pip install -e modules/m5_agentic_orchestration` was re-run to
verify no conflict) and the native Windows venv (where `uv run ruff`
triggered the same resolution). **Revisit this pin deliberately, not by
dropping it**, if `aip_agents/mcp_server.py` is ever actually written and
someone wants the v2 API's capabilities.

**Real results**: NB19's tool fixtures confirmed against real artifacts
(`query_signals("unit-3")` — real cycles, real `nb03_best.json` RUL
model). NB20's full draft→interrupt→approve/reject/decline paths all
exercised against the real graph. NB21's demo assertion suite passed,
and its documented "honest finding" (50 WOs / 6 technicians: FEASIBLE in
10.01s, 0 unscheduled, optimality NOT proven within the time budget) was
reproduced exactly as the notebook's own prose describes it — this
wasn't a new finding, just a confirmation the documented behavior still
holds. NB22's in-process MCP verification passed (3 tools advertised,
write-tool guard refused as designed). NB23's scenario harness: 10
scenarios, 3 declines (after the fix), groundedness=1.0,
evidence_consistency=1.0, expectation_match=1.0 — all exactly 1.0, but
on a small (10-scenario) hand-curated set, not a large benchmark, so this
isn't the same kind of "suspiciously easy" signal as §13's retrieval
hit@5=1.0; it's expected for a deliberately-curated regression baseline,
not something requiring the same scrutiny. **NB24 closed the full loop
for real**: 2 alarms → 2 drafts → 2 approved (human-gated) → 2 scheduled,
2.0s wall time (budget 180s) — the complete sense→detect→diagnose→
prescribe→schedule→act loop, actually executed end to end, not assumed.

Full suite after all fixes: **60 passed, 0 failed**.

## §15 — Phase5 (MLOps + deploy) run for real: NB25-28 (2026-11-30)

Ran all four phase5 notebooks for real, via WSL2.

**NB25 (API layer)**: all 7 routes exercised through FastAPI's `TestClient`
against real artifacts — auth (401 without key, 403 without approver on
approval), schema equality against `SignalResult`/`KnowledgeResult`,
real workorder approval, real CP-SAT scheduling via the API. Passed
clean, no fixes needed.

**NB26 (registry promotion)** hit a real issue, legitimate but not a
gate-logic bug: the exercise picks `cands[0]`/`cands[-1]` (best/worst by
NASA score) from real accumulated MLflow history as stand-ins for a
"good" and "regressed" candidate. That history now includes NB04's real
`cnn1d` run, which only logs RMSE (§12) — no `nasa_score` at all. Sorted
to the bottom by the `None`-pushed-last sort key, it became `cands[-1]`,
and `promote()` correctly refused it for the right reason ("candidate
missing nasa_score") — but the *test* asserted the *regression* refusal
reason specifically, which this candidate doesn't hit (missing-metric and
regression are two different, both-valid refusal paths). Not a defect in
the promotion gate itself. Fixed by using a synthetic worse candidate for
this specific check, symmetric to the notebook's own pre-existing
synthetic "better" candidate a few lines down — decouples the regression-
path test from whatever real MLflow history happens to be present, same
spirit as the `ghost-asset-999999` fix elsewhere. Full exercise after the
fix: 5 ledger events, 2 refusals (regression + missing-reason), 3
promotions (first-ever, Production-with-reason, improvement) — all
behaving as documented.

**NB27 (drift monitoring)**: real results, no fixes needed to the
detection logic — 0/10 stationary batches false-alarmed, 8/8 monitored
features correctly alerted on injected drift, the RUL-prediction-collapse
KS test fired correctly, detection latency 1 window of ramping drift,
9 alerts persisted to the real DuckDB `alerts` table. **Did** fix a
latent crash risk found by tracing the code, not by triggering it: like
NB03/NB12 (§13), this notebook picks its FD subset via an unsorted
`glob(...).stem` pick — but unlike those, it then reads
`feature_meta_{FD}.json`, which **only exists for FD001** (only NB02
ever wrote one; the standalone script never does). Had the glob picked
FD002/3/4 first, this would have crashed with `FileNotFoundError`, not
just silently evaluated a different subset. It happened to pick FD001
both times run, so this was never actually triggered — fixed anyway,
by sorting the candidates and preferring whichever FD actually has its
meta file, before it got lucky a third time.

**NB28 (deploy + quickstart)** — two findings, one deliberately deferred,
one fixed outright:
1. **NUMBERS.md regeneration — deferred by explicit user decision,
   not silently skipped.** This notebook's design fully overwrites
   `NUMBERS.md` every run with a narrower schema than the one actually in
   use (flagged since §9). Asked the user directly rather than deciding
   unilaterally whether to (a) let it overwrite, (b) upgrade the
   generator to the fuller schema first, or (c) skip the destructive cell
   for now and keep the hand-maintained file authoritative. Chose (c).
   Implemented as a durable `REGENERATE_NUMBERS = False` guard in the
   notebook's own source (not a one-off skip at execution time), with a
   comment explaining exactly what's deferred and what "done" looks like,
   so a future `make nb-exec PHASE=phase5` doesn't silently regress this
   again. The generator still runs and collects rows (verified: 7 rows
   from real artifacts, same count NUMBERS.md's hand-maintained version
   independently reflects) — only the destructive write is gated off.
2. **The regenerated `Dockerfile.api` reverted two real, deliberate Stage
   3 fixes** — found by actually running this cell and diffing its output
   against the committed file, not suspected in advance. NB28's embedded
   template dropped `--system` from the `uv pip install` line and changed
   `CMD` back to `["uv", "run", "uvicorn", ...]` from the corrected
   `["uvicorn", ...]`. Both matter together: with no venv in the
   container, `uv pip install` needs `--system` to target the container's
   system interpreter instead of looking for one; once installed
   `--system`, running via `uv run` would try to resolve/sync a project
   venv that deliberately doesn't exist here, reintroducing the uv-sync-
   ish behavior this whole install step exists to avoid. This was a real
   regression risk, not a documentation-vs-reality mismatch like (1) —
   fixed by correcting NB28's own embedded template (with an inline
   comment recording why, so it can't silently regress a third time),
   then re-running to confirm the regenerated file now matches the
   already-correct one exactly (`git diff HEAD` empty).
   `docker-compose.full.yml` regenerated byte-identical to what was
   already committed — no issue there despite being dynamically rebuilt
   every run, not templated.

Full suite after all fixes: **60 passed, 0 failed**. This completes a
real, for-real execution of every one of AIP's 22 notebooks across all
five phases in this checkout.

## §16 — NUMBERS.md/NB28 schema reconciled; a real prior claim corrected (2026-11-30)

Per the user's explicit instruction, reconciled NB28's generator (deferred
in §15) with the fuller hand-maintained schema, rather than leaving the
gap open indefinitely.

**What changed structurally**:
- Added `aip_core.provenance` (`git_commit()`, `device()`) — a shared,
  self-stamping helper any script/notebook can call so a measured
  artifact carries the commit and device it was actually produced under.
- `scripts/run_phase1_pipeline.py` now writes `pipeline_best_{FD}.json`
  per subset (it wrote nothing durable before — only stdout).
- `notebooks/phase1/nb04_cnn_rul.py` now writes `nb04_cnn.json` (same
  gap — MLflow only, no JSON artifact before).
- `notebooks/phase5/nb28_deploy_quickstart.py`'s generator rewritten:
  full schema (`Metric | Value | Dataset | Provenance | Command | Commit
  | Device`), reads every real artifact this program has produced (added
  `nb12_spike_results.json` and `promotion_ledger.json`, neither read
  before), and programmatically auto-flags an exact `hit@5=1.0` and
  sandbox-only faithfulness per this file's own stated rule, instead of
  relying on a human to notice and caption it by hand each time.
  `REGENERATE_NUMBERS` is `True` again now that the schema actually
  matches the hand-maintained one it's replacing.

**Three more real bugs found while doing this work for real, not while
designing it on paper**:

1. **NB04's CNN result was never actually reproducible.** No seed was
   set anywhere (`torch.manual_seed`, nor the `DataLoader`'s own shuffle
   generator). Re-running it for this reconciliation gave three
   different RMSE values across three runs — 16.82 (§12's original,
   now known to be one lucky draw), then 15.68, then 18.0. **This
   corrects a real claim made in §12 and repeated in `SESSION_LOG.md`
   and the program's shared notes**: "first time a complex model has
   actually beaten the simple baselines" was true of one unseeded
   sample, not a reproducible finding. Fixed by seeding both
   `torch.manual_seed(42)` and the `DataLoader`'s generator; confirmed
   reproducible across two more runs afterward (both gave exactly
   18.0). **At RMSE=18.0, the CNN does not beat gradient_boosting
   (17.58-17.59)** — it's close to random_forest's FD001 figure
   (18.66) but not better than the gradient-boosted baseline. The
   honest, corrected finding: on this subset, with this architecture
   and this epoch budget, the simple baseline still wins. That's a
   real result worth having, just not the one originally reported.
2. **`aip_core.device()` doesn't mean what the pipeline script assumed
   it meant.** It reports GPU *availability* in the environment, not
   whether the calling code used one. `scripts/run_phase1_pipeline.py`
   only ever fits sklearn estimators (always CPU-bound) but called this
   helper anyway, and once torch was installed for NB04's sake, it
   started wrongly reporting "GPU, RTX 4060 Ti..." for sklearn results.
   Caught by reading NB28's own generated output and noticing GPU
   showing up on rows that have no business claiming it. Fixed by not
   calling the shared helper from CPU-only code at all — hardcoded the
   CPU string directly, with the helper's docstring strengthened to
   warn against this exact misuse. The four already-written
   `pipeline_best_FD*.json` files had their `device` field corrected
   directly (the measurement itself was never wrong, only its label).
3. **NB12's MLflow query doesn't filter by `fd_set`.** Re-running every
   FD subset back to back (for the reconciliation's reproducibility
   re-checks) surfaced this concretely: `mlflow.search_runs()` with no
   filter returns whichever run of each model family MLflow orders
   first — after re-running FD004 last, NB12's "FD001" comparison table
   silently paired FD001's cnn1d result against **FD004's**
   gradient_boosting/random_forest figures (19.02/2616.0), an
   apples-to-oranges table that happened to look plausible in §13
   because the earlier mismatch (18.58/1115.4 vs the standalone
   script's 18.66/1181.7 for "the same" FD001 random_forest run) was
   dismissed then as "two different real runs, not a contradiction" —
   which was too generous; it was this bug, just not yet caught. Fixed
   by adding `filter_string=f"tags.fd_set = '{FD}'"` to the query. After
   the fix, NB12's own FD001 table now matches the standalone script's
   FD001 figures for gradient_boosting and random_forest exactly
   (17.59/882.0 and 18.66/1181.7) — the correct, intended behavior all
   along.

**Reproducibility re-check, as a side effect of this work**: re-ran the
standalone script for all four FD subsets again. gradient_boosting/
random_forest reproduced **exactly** (byte-for-byte identical RMSE/NASA
to §9/§10) every time — sklearn's `random_state=42` holds. Only the
unseeded CNN didn't, until fixed above. This is itself a small, useful
confirmation that the sklearn baselines are genuinely deterministic and
trustworthy as a comparison point, which the CNN bug could have cast
doubt on if left unexamined.

Full suite after every fix in this section: **60 passed, 0 failed**.
`NUMBERS.md` regenerated for real via NB28 and spot-checked for internal
consistency (the standalone-script FD001 row and the comparison-harness
row now agree exactly on gradient_boosting's figures, as they should).

## §17 — RAG eval-set gap closed: the suspected-leakage flag confirmed real (2026-12-10)

§13's NB09 run flagged hit@5=1.0 as "suspected leakage or a trivially easy eval set until
proven otherwise," not celebrated — the 40-question eval set only covered 12 of 18
corpus docs, leaving the 6 docs added during the same session's corpus deepening
(`heur-vib-0013/0014`, `heur-oil-0015`, `heur-mcsa-0016`, `heur-gear-0017`,
`std-iso17359-0018`) with zero retrieval coverage. Per the user's explicit instruction
(build this before starting the RAG corpus content review), closed that gap: wrote 18
new eval questions (3 per doc) targeting each of the 6 docs' own specific content.
Several of the 6 are deliberate deepenings of an existing doc (BPFI/BSF/FTF vs. the
original BPFO doc; looseness/resonance vs. the original imbalance/misalignment doc) —
these naturally supply the realistic, topically-close distractors the original 18-doc
corpus lacked, without padding the corpus with unrelated filler just to make the eval
harder (that would have compromised the knowledge base's actual content for a metric's
sake, and was deliberately not done).

**The flag turned out to be correct, confirmed not assumed**: hit@5 dropped from 1.0 to
**0.983** (57/58), MRR 0.868, re-run for real against the existing `sandbox/hashing-768`
index (no re-embedding needed — this was an eval-set change, not an indexing change).
Found the exact miss, not left as an aggregate number: `"why balancing doesn't fix a
vibration problem"` (expecting `heur-vib-0014`) returned 5 unrelated docs instead. A
genuine, explainable limitation of the deterministic hashing-based fallback embedding
backend (no real semantic model), not a corpus or `retrieve()` bug — the query is
phrased abstractly, with no literal keyword/n-gram overlap with `heur-vib-0014`'s own
vocabulary (looseness, resonance, phase, bump test), so neither the hash-based dense
side nor BM25's lexical side has anything to latch onto. Still clears the ≥0.8 gate with
room to spare; reported honestly as the real, specific finding it is, not smoothed into
"1 miss, ignore it."

Full suite still green. `NUMBERS.md` updated with the real before/after figures.

---

## §18 — Portfolio presentation deck built and saved locally (2026-12-13)

A 56-slide presentation covering all three projects (AIP, AEE, SIE) for a
non-specialist audience, requested in plain language and in extreme detail. It
lives in **this** repo — `docs/presentation/` — because AIP is the first project
in the series, though the deck covers all three. Published privately as a Claude
artifact; `docs/presentation/source/` is byte-identical to what was published
(verified by `diff -r`, so the two cannot drift silently), and `deck.html` is a
self-contained local copy that opens in a browser with no build step.

This is a documentation artifact, not code: no module, notebook, test or
dependency changed, and no figure was newly measured. Every measured figure on
the slides was taken from the three repos' own `NUMBERS.md` and re-checked
against those files while building it.

**Two real figure errors were found by that check, and both were in the deck
only — the repos' own `NUMBERS.md` were correct in both cases:**

1. A slide stated the NB04 CNN's seed-to-seed spread as "15.7 to 18.7". The real
   recorded spread (§17's own reconciliation, and the correction recorded above)
   is **16.82, then 15.68, then 18.0** — the 18.7 upper bound was never measured
   anywhere. Corrected on the slide to the three real values.
2. A slide stated SIE's decision-contamination classifier "first appeared 77.6%
   accurate". SIE's `NUMBERS.md` records **raw accuracy 0.725**, misleading on a
   **77%-positive** imbalanced label set, with **balanced accuracy 0.790** as the
   honest measure. The slide had conflated the class balance (77%) with an
   accuracy figure. Corrected to state all three numbers as recorded.

Both are a direct argument for the §16-style discipline of re-deriving every
figure from `NUMBERS.md` rather than from memory or from a prior draft.

**A layout constraint worth recording for anyone editing these slides:** a slide
is 1920x1080 with 128px padding, leaving **824px of usable height**, and content
past that is clipped silently. The first draft had **28 of 42 slides over that
limit**, 13 of them by 170-365px. Resolved by splitting the dense slides rather
than cutting content (42 -> 56 slides, nothing removed); all 56 now measure
566-798px. Two genuine CSS defects were fixed in the same pass: `.footer` was
absolutely positioned with no positioned ancestor, and `.flag`/`.panel` sibling
paragraphs had no margin between them.

Full suite still green (60 passed). No `NUMBERS.md` change — nothing was measured.

**Ruff is NOT clean, and this is recorded rather than glossed over.** `ruff check .`
reports 3 pre-existing errors — `I001` import ordering in
`modules/m5_agentic_orchestration/src/aip_agents/graph.py` and `.../tools.py`, plus one
`E501` (105 > 100) at `graph.py:55`. Confirmed pre-existing, not introduced here: both
files are untouched by this change (`git status` clean for `modules/`), and the same 3
errors appear under ruff 0.17.6 from both the Windows venv and the WSL venv, so this is
not an environment artifact. Standing rule 4 ("ruff must be clean before any commit")
is therefore violated by the repo's current state, independently of this docs-only
commit; the pre-commit hook does not run ruff, so nothing blocked. Left unfixed here
deliberately — mixing an unrelated source-code lint fix into a documentation commit
would be worse practice than recording it as an open item. **Resolved in §19, in its
own commit.**

---

## §19 — Ruff restored to clean; the real cause was a missing isort config (2026-12-13)

Fixes §18's open item. The three reported errors turned out to be a symptom, not the
problem.

**Root cause.** Ruff infers first-party packages from its `src` setting, which defaults
to `./src`. This repo's packages live in `modules/*/src` and `shared/*/src`, so ruff
could not see any of them and classified every `aip_*` import as third-party. Its `I001`
"fix" for `aip_agents/graph.py` was therefore to merge the first-party import block into
the third-party one — i.e. ruff was wrong and the file's hand-written grouping (stdlib /
third-party / first-party) was right. Fixing the code to satisfy ruff would have made
the grouping worse.

**Fix.** Added `[tool.ruff.lint.isort] known-first-party` to `pyproject.toml`, listing
the six packages — the same set as `REPO_PACKAGES["asset-intelligence-platform"]` in
`scripts/check_vocab.py`, with a comment pointing at that correspondence so the two
lists are kept together. `graph.py`'s I001 disappeared immediately, confirming the
diagnosis.

**It was wider than three errors, and that is worth recording.** With first-party
detection correct, ruff found **19 errors, not 3** — 16 further `I001`s across m1, m2,
m4, m5, m6, `scripts/run_phase1_pipeline.py` and `scripts/smoke_test.py`. Those files
were not previously "clean"; they were passing only because ruff mis-grouped every repo
package the same wrong way, so no file looked inconsistent. 18 were auto-fixed by
`ruff check . --fix` (pure import reordering). The one remaining, `graph.py:55` E501
(105 > 100), was fixed by hand by hoisting a twice-repeated `sig["evidence_strength"]`
subscript into a local — shorter and with no behaviour change.

**Verified, not assumed:** `ruff check .` reports "All checks passed!" from both the
WSL venv and the Windows venv (ruff 0.17.6 in both, reading the same `pyproject.toml`),
and the full suite is **60 passed** after the reordering — relevant because 7 of the
touched files are test modules and import order can in principle matter.

No functional change: imports reordered, one local variable introduced, one config
block added. Standing rule 4 holds again.

---

## §20 — NB28's `NUMBERS.md` header de-staled, and a wrong CNN figure found while doing it (2026-12-13)

`NUMBERS.md` still carried a standing block saying the RAG-corpus review was
"deliberately deferred" and that **"No claim from these rows may enter a paper,
publication, or public write-up before that review happens."** That has been false
since `d771e10` (2026-12-12), when all 18 documents were reviewed and approved. The
text's real source is the `md = [...]` header template inside
`notebooks/phase5/nb28_deploy_quickstart.py`, which re-emits the header on every run —
so editing `NUMBERS.md` alone would have been undone by the next execution.

**Fixed in both places, and verified byte-identical**: the generator's template and the
live file's header now match character for character (1,410 bytes each, confirmed by
`ast.literal_eval`-ing the template and diffing it against the file), so a future NB28
run is a header no-op rather than a silent revert. The replacement states the review is
complete, cites the commit and date, and records that the publication bar is lifted —
it does not simply delete the rule, because the rule's resolution is itself the record.

Verified rather than assumed before writing those claims: all 18 corpus docs carry
`review_status: REVIEWED - approved as-is by Sumedh Bhalerao, 2026-12-12`, there are
exactly 18 of them, and `d771e10` is dated 2026-12-12 with the matching message.

**Two more stale items in the same generator, also fixed.** (1) The `hit@5 == 1.0`
auto-flag note still said the eval set "covers only 12 of 18 docs" — untrue since §17
expanded it to all 18. Reworded to state the rule itself rather than a specific, now-
historical corpus state. (2) A warning comment was added above `REGENERATE_NUMBERS`
recording a genuine data-loss trap: the generator emits **one** RAG-retrieval row, but
`NUMBERS.md` deliberately holds **two** — the superseded 12-doc row kept beside the
expanded 18-doc one, which together record a real before/after (§17). A regeneration
would silently collapse them. This is why the header was edited surgically in place and
NB28 was **not** re-executed. The generator's row logic is deliberately unchanged; see
the open question below.

**A real wrong figure found while reading the template.** It said the 1D-CNN's unseeded
runs "varied 15.68-18.66", and that had propagated into `NUMBERS.md`'s RUL RMSE row.
§16 is explicit that the three unseeded draws were **16.82, 15.68 and 18.0**, and that
**18.66 is random_forest's FD001 RMSE** — a different model's baseline score, which §16
cites only to say the seeded CNN is "close to random_forest's FD001 figure (18.66) but
not better than the gradient-boosted baseline." The generator had borrowed that number
as the CNN's own upper bound. Corrected to **15.68-18.00** in both the template and the
file; no instance of the wrong range remains anywhere in tracked source. The
presentation deck was already correct ("16.8, then 15.7, then 18.0"), so nothing
downstream needed changing.

The note at line 31 of `NUMBERS.md` — "eval set covers only 12 of 18 docs" — was
checked and **deliberately left**: it sits on the superseded 12-doc row and accurately
describes the state at that measurement. It is history, not staleness.

**Verified:** full suite **60 passed** (pytest exit code 0, captured directly rather
than through a pipe, after an `echo`-masked exit code nearly hid it — the same trap as
§19); `ruff check .` "All checks passed!" with an unmasked exit code; NB28 still parses
and round-trips through jupytext (8 cells); all 15 data rows and both RAG rows intact.
No `NUMBERS.md` figure was re-measured — one was corrected to match §16.

**Open question raised for the repo owner, not decided here:** should NB28 learn to
preserve the superseded 12-doc row, or should `NUMBERS.md` stop being machine-regenerated
now that it holds hand-curated history? Either was defensible; both were design calls.
**Answered in §22** — the repo owner chose to stop regenerating it.

---

## §21 — README status sections were badly stale and actively understated the work (2026-12-13)

Asked how to present these projects, I checked what a visitor actually reads first and
found that **two of the three repos' README status sections told a reader the work did
not exist.** This repo's said *"Rebuilding. No figure has been measured on real data in
this repo yet — `NUMBERS.md` is intentionally empty."* There are 15 measured rows.
`docs/research/REPRODUCE.md` opened with the same claim. Both are now corrected: the
status section states what was actually built and measured (22 notebooks, 60 passing
tests, 15 figures), with the headline results and their caveats attached.

Three accuracy problems were caught in my own replacement text before it was committed,
all by checking `NUMBERS.md`'s own columns rather than trusting a recollection:

1. I first attributed **RMSE 17.14 on FD003** to the notebook pipeline. It comes from the
   standalone script; the notebook pipeline's figure is 17.58 on FD001. Corrected to name
   both paths separately.
2. I listed the **CP-SAT 50-work-order scale check under a "real C-MAPSS data" heading**.
   Its provenance column says `synthetic` — the scheduling problem is constructed. It now
   says so explicitly, and notes it proves the solver scales, not that the schedule is
   good. This is exactly the provenance error standing rule 1 exists to prevent, and it
   was mine, in the file a reader sees first.
3. A test count was nearly stated from the first progress line of `pytest -q` output,
   which **wraps** — AEE's read 72 on line one and 76 across both. The counts in all
   three READMEs are from the full output.

The 1D-CNN bullet deliberately states that the CNN **does not** beat the baseline and
that an earlier claim was withdrawn, rather than quietly omitting it. A status section
that only lists wins would misrepresent what this repo is for.

---

## §22 — `NUMBERS.md` is no longer machine-regenerated (2026-12-13)

Decided by the repo owner, closing the open question §20 left: **NB28 no longer writes
`NUMBERS.md`.** The regeneration model was correct when the file was a pure projection of
artifacts on disk. It stopped being correct once the file accumulated curated history a
generator cannot reconstruct — most clearly the superseded 12-doc RAG retrieval row kept
beside the expanded 18-doc one, which together record a real before/after (§17).

**The trap is no longer hypothetical; running the new code measures it.** The generator
reaches **14** figures from real artifacts. `NUMBERS.md` holds **15** rows. A single run
of the old code on this machine, today, with every artifact present, would have written
14 rows over 15 and silently destroyed the superseded row. §20 reasoned this out from the
code; this run demonstrates it.

**What replaced it.** The notebook still reads every artifact, still builds the same rows,
still applies this file's own exact-`1.0` rule — and then reports instead of writing. On
this run it printed: 13 of 14 already recorded; one not found; and one exact-`1.0` metric
(`Agent eval harness`) to re-confirm is still captioned as suspect. The one "not found" is
the RAG retrieval row, and it reads that way **because** `NUMBERS.md`'s copy is
hand-captioned — exactly the benign false positive the function's own docstring predicts.
That failure direction was chosen deliberately: a false "not recorded" suggests a row to a
human, and can never remove one.

There is deliberately **no flag to re-enable writing**. The original failure mode was a
`REGENERATE_NUMBERS = True` default sitting next to code that could delete curated rows,
one edit away from doing it again. §20's byte-identical header check is now moot too: the
header template is gone from the notebook, so the header exists in one place instead of
two that had to be kept in step by hand.

**Verified:** NB28 executed end-to-end (exit 0) and `NUMBERS.md`'s md5 was **unchanged by
the run** — checked before and after, not inferred from reading the code. No write path to
the file remains anywhere in the notebook. Full suite 60 passed, ruff clean, hook clean.

---

## §23 — IMS bearing data is out of scope for this repo, permanently (2026-12-13)

**Decided by the repo owner: the IMS bearing run-to-failure dataset will not be developed
here. That work belongs to a separate project.**

This closes what every status summary since §9 has carried as a pending item. It was
never a blocker — no notebook has ever read real IMS data, and every run-to-failure signal
in this repo is synthetic and labelled as such — but it was repeatedly described as
"parked", "deferred", or "not yet consumed", which implied a trigger condition that would
eventually fire. There is none. It is a scope decision, and the wording in `docs/DATA.md`
and §8 now says so rather than leaving a reader to infer an unfinished task.

Two things deliberately **not** done as a consequence:

- The dataset stays in `docs/DATA.md`'s ledger. It was genuinely fetched and verified from
  this checkout (1,061.9 MB, §8/§9) and that provenance is worth keeping on the record.
  Removing it would erase a real, correct finding about NASA's download redirects.
- The 1,061.9 MB of archives in `data/` (gitignored) are left in place. Deleting a
  downloaded dataset is the repo owner's call to make about their own disk, not a tidy-up
  to perform unasked, and the download is re-fetchable per `docs/DATA.md` either way.

The `health_index` module and NB05/NB06 continue to reference IMS only as the *shape* their
synthetic signals imitate, which is accurate and needs no change. `docs/LIMITATIONS.md`
already states that every run-to-failure figure here is synthetic; that statement is now
permanent rather than provisional.

No code, test, or measured figure changes. Full suite 60 passed, ruff clean, hook clean.

---

## §24 — `mlruns/` was accumulating orphaned artifact dirs; the test suite was the source (2026-12-13)

**Triggered by a question that turned out to have a different answer than expected.**
Asked to find duplicate output/results folders and regenerate a single clean copy.
There are none: each repo has exactly one working output directory
(`data/processed/`) and one committed deliverable, AEE and SIE are spotless, and
AIP's `data/processed/reports/` is an `nb10` → `nb11` pipeline handoff, not a second
copy. No re-run was needed or done.

**A correction to an earlier characterisation of `mlruns/`.** It had been described
in conversation as a second MLflow store left over from an old config, and as
something whose deletion would lose run records. Both were wrong. `mlruns/` holds no
`meta.yaml`, no params and no metrics — nothing MLflow calls a run. It is purely the
*artifact* half of the single SQLite store mandated by `CLAUDE.md` rule 6
(`sqlite:///data/processed/mlflow_local.db`), which holds all 24 runs, every one
from 2026-11-30. Standard MLflow behaviour: with a SQLite backend and no
`--default-artifact-root`, a new experiment's artifact location resolves against the
CWD, so artifacts land in `./mlruns/<exp>/<run>/artifacts`.

**The measured state.** 96 artifact directories against 24 runs: 20 matched a live
run, **76 were orphans referenced by nothing**, dated 2026-11-30 (46), 12-10 (4),
12-11 (2) and 12-13 (24 — that day alone).

**Root cause, tested rather than inferred.**
`modules/m2_signal_intelligence/tests/test_models.py` passes
`tracking_uri=sqlite:///{tmp_path}/mlflow.db` but never overrides the artifact root.
MLflow therefore wrote the artifacts into the repo's own `mlruns/`, and pytest then
deleted the temp tracking db — orphaning them instantly. Confirmed by counting before
and after a single run of that one test file: 96 → 98, **two stray directories per
run, forever**. It is the only test in any of the three repos that touches MLflow, so
this accounts for the whole accumulation.

**Fix: test-only, deliberately.** `monkeypatch.chdir(tmp_path)` keeps the artifacts
inside the directory pytest already cleans up. No production code was changed, and
that was the point — in a notebook run, artifacts landing in `<repo>/mlruns` beside
the SQLite db is the intended layout, and the 20 live directories are correctly
referenced from the db's `artifact_uri`. Changing `train_baselines` would have moved
real artifacts for no benefit and orphaned those 20. The leak was a test-hygiene
defect (a test writing outside its own tmp dir), not a library one.

The test now snapshots `paths.root / "mlruns"` before and after and asserts equality,
so the leak cannot return silently. **Verified the guard actually bites** rather than
assuming it: with the `chdir` line disabled the test fails, exit code 1, naming the
two leaked directories — the same trap as §19's masked exit codes and the tautological
assertion caught during SIE's phase-5 work.

**Cleanup.** Deleted 80 orphan directories (136.8 KB), keeping the 20 live ones —
80 not 76 because verifying the leak and then proving the guard bites each created
two more. Confirmed afterwards that every remaining directory maps to a live db run,
that none of the 20 was removed, and that each still holds its `features.json`.

**Post-cleanup integrity, checked through MLflow's own client, not the filesystem:**
24 runs readable, 20 artifacts resolve, 4 do not — and those 4 were already
dirless *before* the cleanup (the pre-cleanup scan recorded exactly "sqlite runs with
no dir: 4"). All 4 are `cnn1d-FD001` runs, which go through `cnn_rul.py` and never
log a `features.json` at all; only `train_baselines` does. Nothing was lost. Best run
still queryable (`cnn1d-FD001`, RMSE 15.68 — one of the *unseeded* draws recorded in
§16, not the seeded 18.00 figure in `NUMBERS.md`).

No measured figure changed, so `NUMBERS.md` is untouched.

---

## §25 — The deck had drifted from the repos; four figures were wrong (2026-12-13)

**Triggered by re-auditing rather than re-asserting.** Asked what was done and
what was pending, and checked instead of repeating the previous answer. Everything
*inside* the three repos is genuinely finished — all clean and in sync, every
`SESSION_LOG.md` "Next" line reads nothing pending, every open question in the three
`plan.md` files closed. But the presentation deck, committed as `3c0c38c` with five
commits landing after it, had drifted from the repos it describes. It is the one
artefact an outside reader actually opens, so a wrong figure there costs more than a
wrong figure in a source file.

**Four wrong figures, each re-derived from the repos rather than from memory.**

| Slide | Said | Now | Why |
|---|---|---|---|
| `exec-scale` | 182 tests | **184** | AIP 60 + AEE 76 + SIE **48**. SIE gained two tests in `09c6989` (pinning narrative embedding). Genuinely stale. |
| `exec-scale` | 19 decision records | **18** | AIP 5 + AEE 6 + SIE 7, excluding each repo's `000-template.md` — a template records no decision. 21 files exist in all. 19 matched neither count, and no ADR was added after the deck commit, so this was **wrong when written**. |
| `exec-scale` | 40 measured figures | **46** | `NUMBERS.md` data rows: AIP 15 + AEE 19 + SIE 12, matching both READMEs. Also **wrong when written**. |
| `p3-results` footer | 46 tests passing | **48** | Same SIE change; §14 of SIE's `plan.md` records "48 passed". |

Two of those were never right, which means the deck README's claim that every figure
"was checked against that file when the deck was built" did not hold. That sentence
is now replaced by what actually happened, plus an instruction to re-derive a figure
from its source repo rather than copy it from another slide.

**A stale statement, not just a stale number.** `p1-honest` described the unused IMS
bearing dataset as "deliberately not used, to avoid widening scope **before the other
two systems existed**" — a deferral with a trigger condition that has since passed.
§23 made that a permanent scope decision. The slide now says so. This is the same
implication already corrected in `docs/DATA.md` and §8; the deck was simply missed at
the time. `exec-scale`'s "4 public datasets ... checked before use" was reworded for
the same reason: one of the four was never used.

**A near-miss worth recording.** The reworded `p1-honest` paragraph measured 810px
against a 768px original — one extra wrapped line, still inside the 824px hard budget
but past the 800px flag. Rather than accept "it fits", the wording was tightened to
218 characters (the four-line budget at that column width is 224) and the slide
returned to exactly 768px. Without a committed height checker this would have shipped
unnoticed, which is the argument for the next part.

**The tooling the README promised but the repo did not have.** The README told an
editor to regenerate `deck.html` from `source/` and to re-check slide fit. Neither
tool existed in the repo; the height checker lived only in a session scratchpad that
gets wiped. Both are now committed under `docs/presentation/`, standard library only
so they run from a bare checkout:

- `build_deck.py` — `source/` → `deck.html` + `speaker-notes.md`. **Verified by
  round-trip before being trusted:** run against the unedited `source/`, it
  reproduced the committed `deck.html` and `speaker-notes.md` **byte-identically**.
  Only then was it used to build anything new.
- `measure_slides.py` — ported from the scratchpad original and **verified to produce
  identical heights on all 56 slides**, before and again after the lint fixes, so the
  port changed no behaviour. Exits non-zero if any slide is over budget.

`pyproject.toml` gains one per-file `E501` ignore for `build_deck.py`, which embeds
the viewer CSS and JS as verbatim literals — reflowing them to satisfy a Python
line-length rule would change generated output for no benefit.

**Both copies fixed, as the repo owner chose.** The committed copy and the published
artifact (`1797130722-bb90` → `1797155160-eea7`, 58 own files = `deck.json` +
`deck.css` + 56 slides). The live copy was read back afterwards to confirm it carries
the new values, rather than trusting the publish result.

**Verified:** all five stale strings now absent from `source/` *and* `deck.html`, all
five new values present in both; all 56 slides ≤ 800px; rebuilt `deck.html` still has
56 slides, 56 unique ids, 10 section dividers, inlined CSS, and zero `<aside>` left in
the visual page; `speaker-notes.md` covers all 56 across 10 sections. Full suite 60
passed, ruff clean, vocabulary and coupling hook clean. No measured figure changed —
these are the deck's *descriptions* of measurements — so `NUMBERS.md` is untouched.
