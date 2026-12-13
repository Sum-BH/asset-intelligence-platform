# SESSION_LOG.md

Chronological journal of what actually happened. Distinct from `plan.md`
(which records decisions and rationale) — this records mechanics and
sequence.

## 2026-11-30

- **Stage 0 — audit.** Read-only audit across AIP/AEE/SIE: git state,
  banned-vocabulary scan, full AIP inventory with per-notebook dataset
  mapping, vision-removal footprint, dataset license verification at
  primary sources, AEE's event-count reconciliation, dependency audit.
  Findings written to `O:\my_workspace\projects\AUDIT_2026-11-30.md`
  (outside all three repos). Resolved: bare "gate"/"stand" excluded from
  the automated vocabulary hook (OI-11).
- **Stage 1 — archive and reset AIP's history.** Archived the full
  pre-rebuild repo (including `.git`) to
  `O:\my_workspace\_archive_aip_2026-11-30`. Deleted the live folder's
  contents, re-initialized git with a minimal single commit
  (`LICENSE`/`.gitignore`/placeholder `README.md`), force-pushed. Verified
  from a fresh clone: 1 commit, zero banned vocabulary. AEE and SIE were
  deliberately left untouched (already clean, single-commit) rather than
  wiped for no benefit.
- **Stage 2 — environment and sync hardening.** Created the shared
  `aip_aee_sie_venv` inside AIP, the untracked `aip-aee-sie.code-workspace`
  at the parent level, and per-repo `.gitignore`/`.gitattributes`/
  `.env.example`/`start.ps1`/the pre-commit vocabulary+coupling hook
  (`scripts/check_vocab.py` + `.githooks/pre-commit`, byte-identical across
  all three repos) + `docs/series/SERIES.md` (byte-identical, verified by
  diff). Hook tested against a deliberate violation (caught it correctly)
  and a real clean commit (passed). Committed and pushed in all three
  repos.
- **Stage 3, part 1 — AIP rebuild (forked work).** Two parallel background
  forks ported the 6-member workspace: Fork 1 handled `shared/aip_core`,
  `m1`, `m2`, `m4`, the RAG corpus, and implemented the net-new series
  contracts (`aip_risk_export_v1`, `aip_decision_lineage_v1`) in
  `contracts.py`. Fork 2 de-visioned `m5`/`m6` and ported notebooks
  phase1/phase2/phase4 as jupytext `.py` twins.
- **Session paused.** User requested a 7-hour sleep. Fork 2 was mid-way
  through notebook phase5 porting when stopped deliberately (rather than
  let the OS suspend it ambiguously mid-network-call). Actual on-disk state
  verified by direct file inspection (not trusted from the fork's own
  self-report) and written to `.agent-notes/PARKING_NOTE.md`. A stray
  scheduled wakeup check fired after the pause instruction landed but
  before the system actually slept — recognized as stale, cancelled, held
  as parked per the user's explicit instruction.
- **Session resumed.** Re-audited the paused state end-to-end via two
  parallel read-only agents (one re-verifying every claim in the parking
  note against the live repo, one checking the venv/archive/sibling-repo
  state) — everything matched except one trivial note (the placeholder
  `README.md` already existed, contrary to the parking note's phrasing).
  Got the user's explicit call on two open decisions: drop `ai4i2020` from
  the dataset registry; accept 22 notebooks as the final count rather than
  force an uninstructable "20" cap (the arithmetic in the original scope
  note never worked — 28 minus 6 vision notebooks is 22, not 20).
- **Stage 3, part 2 — finishing the rebuild.** Ported `deploy/docker/`
  (missing entirely, newly discovered — NB28 needs `docker-compose.yml` to
  exist). Two more parallel forks: one ported notebooks phase5 (NB25–28,
  de-visioned, vocabulary-fixed, `NUMBERS.md` target consolidated to root),
  one built out `docs/adr/` (ported 000–003, added a moot-decision
  addendum to 003, wrote new 004 and 005, rewrote the index). Directly:
  dropped `ai4i2020` from `config.py` + its test; installed all 6 workspace
  members plus dev tooling into the shared venv (discovering and fixing
  two real environment bugs along the way — `uv run` silently creating its
  own `.venv` instead of using the shared one, fixed via
  `UV_PROJECT_ENVIRONMENT`; the `Makefile`'s `setup:` target and the
  archived `Dockerfile.api` both still using the banned `uv sync`, fixed to
  match the `uv pip install -e` sequence); ran the real test suite
  (24 passed; 5 test files blocked by a Windows Application Control policy
  rejecting `duckdb`'s and `ortools`' compiled extensions — confirmed as an
  OS policy, not a code defect, and documented rather than worked around);
  ran the pre-commit hook against the full tree (passed clean). Wrote
  `plan.md`, `CLAUDE.md`, the real `README.md`, `NUMBERS.md`,
  `docs/DATA.md`, `docs/LIMITATIONS.md`, `docs/research/*`, this file.
- Committed (`22df580`) and pushed. AIP's Stage 3 rebuild is live on
  GitHub.
- **duckdb/ortools resolution.** Diagnosed precisely (not guessed): Smart
  App Control, confirmed On/Enforced via registry, confirmed as the exact
  cause via the `Microsoft-Windows-CodeIntegrity/Operational` event log
  (events 3033/3077 naming `_duckdb.cp311-win_amd64.pyd` and
  `uuid_utils/_uuid_utils.pyd` specifically). User chose not to disable a
  security feature for this. Checked for Docker (not installed) and WSL2
  (already installed, Ubuntu 26.04, just needed starting) — used WSL2.
  Installed `uv` there, a matching Python 3.11, created a venv on WSL's
  native filesystem, installed all 6 workspace members as editable
  installs pointing at the same source tree via `/mnt/o/...` (no code
  duplication). Both packages import cleanly inside WSL2. Running the
  previously-blocked tests there surfaced one real, pre-existing bug in
  `m1/cmapss.py` (a `polars` schema mismatch from NASA's trailing-space
  line format, never caught before because this code had never actually
  been executed) — fixed with one line (`extra_columns="ignore"`). Full
  suite afterward: 60 passed, 0 failed, 0 errors. Updated `plan.md` §7,
  `CLAUDE.md`, and `docs/LIMITATIONS.md` with the exact diagnosis and the
  reproducible WSL2 setup.
- Committed (`70ee46d`) and pushed.
- **RAG corpus deepened.** User asked about the RAG-corpus-rewrite
  workstream; discovered and corrected a mistake — the assistant had
  initially described the 12 corpus docs as near-empty stubs based on a
  truncated read, when they actually already had complete, substantive
  content (Symptom/Heuristic/Action window/Pitfalls). Corrected this to
  the user directly before proceeding. User then explicitly asked the
  assistant to draft/deepen the corpus content itself and deferred their
  own review ("I am not going to review now... keep this documented and
  tell me at the appropriate time") — overriding the original "mine to
  write, not yours" scoping for now, with the review step deferred, not
  removed. Deepened all 12 existing docs (added related-fault-mode and
  cross-check sections) and wrote 6 new docs filling real coverage gaps
  (bearing inner-race/ball/cage defects, looseness/resonance
  discrimination, oil analysis, broken-rotor-bar/eccentricity, gear
  progression staging, a condition-monitoring methodology standard
  summary) — deliberately staying out of SIE's actual territory
  (signal-based sensor-drift detection). Verified: m4 test suite still
  passes (10/10), pre-commit hook passes clean. Updated `plan.md` §6 and
  `.agent-notes/aip_aee_sie_program.md` with the standing reminder to
  surface this to the user at the right trigger points later.
- Committed (`ad35f51`) and pushed.
- **First real-data execution.** User directed exercising AIP on real data
  next (per W1/standing rule 1 — nothing claimed until actually measured).
  Verified the flagged `cmapss` download-URL discrepancy (plan.md §8) via
  live web fetch before trusting it: found the URL was wrong twice over —
  `nk8v-ckry` is NASA's unrelated PHM 2008 Challenge record, and the whole
  `data.nasa.gov/download/<id>/...` path format is gone regardless of
  identifier. Fixed both `cmapss` and `ims_bearings` to the current
  `data.nasa.gov/docs/legacy/<file>.zip` pattern (confirmed via live fetch,
  not guessed). Ran `make data`'s underlying command for real: C-MAPSS
  (12.4 MB) and IMS bearings (1061.9 MB) both downloaded and extracted
  successfully into `data/raw/` (IMS ships as three `.rar` archives per
  test rig — not yet consumed by any code, not a blocker).
  Discovered `scripts/smoke_test.py` and `scripts/run_phase1_pipeline.py`
  were referenced by the `Makefile` but never actually ported during
  Stage 3 — a real miss. Ported both verbatim (vocab-clean, matched
  current module APIs already). Running them for real surfaced two more
  genuine, pre-existing bugs neither caught by the unit test suite (which
  only exercises small hand-built frames, not the actual NASA files):
  `smoke_test.py`'s DuckDB check used a now-incompatible `.fetchone()` call
  on the installed duckdb 2.0.1 (fixed to `.fetchall()[0][0]`), and
  `cmapss.attach_test_rul` failed to parse `RUL_FD001.txt` as numeric
  because of the same NASA trailing-space quirk already known for the
  train/test files, just in a different file (fixed with an explicit
  `.str.strip_chars().cast(pl.Int32)`). Re-ran the full suite after both
  fixes inside WSL2: 60 passed, 0 failed — unchanged, since both bugs were
  only reachable via real files, not the synthetic test fixtures.
  Ran `scripts/run_phase1_pipeline.py --dataset real --fd FD001` for real
  and got AIP's first actual measured result: gradient_boosting (best)
  RMSE=17.59 cycles, NASA score=882.0; random_forest RMSE=18.66, NASA
  score=1181.7; RUL cap=125; 12 of 21 sensors selected as informative.
  MLflow and Ollama both fell back to their documented local/dry-run paths
  as designed (neither running on this machine) — not a defect. Recorded
  this in `NUMBERS.md`, and flagged (not yet fixed) a real inconsistency
  discovered in the process: `NUMBERS.md`'s header says it's regenerated
  by NB28, but NB28's generator writes a narrower table schema than the
  one actually in the file and has no path for a script-produced figure —
  running NB28 for real would silently overwrite this row. Also corrected
  a stale `docs/LIMITATIONS.md` paragraph that still said the RAG corpus
  was "12 docs, owned by the repo author" (pre-dating the deepening to 18
  assistant-drafted docs earlier this session). Full detail: `plan.md` §8–9.
- **Next**: stage and commit all of the above (config.py URL fixes,
  cmapss.py RUL-parsing fix, smoke_test.py fetchone fix, the two newly
  ported scripts, NUMBERS.md/LIMITATIONS.md/plan.md updates), show the
  file list, stop for approval as always.
- Committed (`5db92a3`) and pushed.
- **All four C-MAPSS subsets run for real.** Ran
  `scripts/run_phase1_pipeline.py --dataset real` for FD002, FD003, FD004
  (FD001 already done above) — no further code changes needed, both
  earlier fixes held across all four. Results: FD002 best random_forest
  RMSE=17.64/NASA=2419.2; FD003 best gradient_boosting RMSE=17.14/
  NASA=1076.9; FD004 best gradient_boosting RMSE=19.02/NASA=2616.0. Found
  and documented a real pattern (not a bug): the two multi-operating-
  condition subsets (FD002/FD004) both use all 21 sensors as
  "informative" and both score consistently worse on the NASA metric
  despite similar RMSE to the single-condition subsets. Also found a real
  operational constraint: two pipeline runs can't share the local
  `aip.duckdb` file concurrently (exclusive file lock) — subsets had to
  run sequentially, not in parallel. Recorded in `NUMBERS.md`/`plan.md`
  §10. Committed (`04d37eb`) and pushed.
- **AEE Stage 4 P0 charter**, moved to directly from AIP's real-data
  work per the program's stage sequence. Adopted two Stage-0-audit
  findings: corrected ADR-001's event count for CARE to Compare (44
  published/45 current-Zenodo, not the ~28 figure that described an
  unrelated dataset) and removed AEE's `langchain-ollama` pin. Wrote
  AEE's `00_charter/README.md`, `docs/adr/001`+`005`, `docs/DATA.md`,
  `docs/LIMITATIONS.md`, `CLAUDE.md`, `plan.md`, `SESSION_LOG.md`.
  Flagged a CC BY-SA 4.0 share-alike nuance for any future derived-data
  publication. Folded in AEE's own pending `start.ps1`
  `UV_PROJECT_ENVIRONMENT` fix. No Phase 1+ code written. Committed
  (`67305f0`) and pushed.
- **SIE Stage 5 P0 charter**, same pattern. Resolved "Design Problem A"
  by evidence (TEP's 20-fault taxonomy has no sensor-fault class, so
  synthetic injection is necessary) and removed SIE's `langchain-ollama`
  pin. Wrote SIE's `00_charter/README.md` (with a concrete, measurable
  "contaminated decision" definition for its Phase 3), `docs/adr/001`+
  `007` (numbered to match `.env.example`'s pre-existing forward
  reference), `docs/DATA.md`, `docs/LIMITATIONS.md`, `CLAUDE.md`,
  `plan.md`, `SESSION_LOG.md`. Flagged 3W's instrument-fault relevance as
  genuinely unverified. Folded in SIE's own pending `start.ps1` fix. No
  Phase 1+ code written. Committed (`81ca6e0`) and pushed. This closed
  out the P0/charter stage for all three repos in the series.
- **First real notebook execution: phase1 NB01-06.** Moved back to AIP
  per the user's explicit direction for "more AIP real-data work."
  `nb01_ingest_eda.py` auto-detects real data and picked up the real
  FD001 files downloaded earlier without any code change. Found and
  fixed three more real bugs surfaced only by actually running these
  notebooks for the first time (all documented in detail in `plan.md`
  §11, not repeated here): the same NASA trailing-space bug recurring in
  NB01's own pre-promotion inline parser (twice — the main parse and the
  RUL-file read), and `nb02_features.py` calling a `.arrow()` method that
  doesn't exist on this duckdb version's cursor object (fixed to
  `.to_arrow_table()`, found by directly introspecting the object rather
  than guessing a second time after `.fetch_arrow_table()` also failed).
  Also found and fixed a real test-isolation bug this session's own
  real-data work caused: `test_declines_on_absent_evidence` relied on
  asset `"ghost-asset-99"` mapping to a nonexistent unit 99 in the shared
  `data/interim/nb_aip.duckdb` — true only by accident while that file
  was empty, false the moment NB01 populated it with real FD001 data
  (which has 100 real units, 99 included). Fixed by using a unit number
  past any real dataset's range instead of relying on ambient emptiness.
  Also fixed a staleness bug noticed while in this code:
  `nb28_deploy_quickstart.py` hardcoded its RUL-row provenance note as
  "synthetic FD00S" unconditionally — added `fd_set` to `nb03_best.json`
  so NB28 derives `synthetic`/`public-real` dynamically instead. NB01-03,
  05, 06 ran clean on real data; NB04 (1D-CNN) self-skipped as designed
  (torch not installed in the WSL venv — documented, honest behavior).
  Recorded NB03's notebook-pipeline result in `NUMBERS.md`
  (gradient_boosting RMSE=17.58/NASA=879.6 — a close independent
  cross-check against the standalone script's 17.59/882.0 on the same
  real FD001 data, not bit-identical since the two pipelines' feature
  code differs). Full suite re-run twice after the fixes: 60 passed, 0
  failed both times.
- **Next**: stage and commit the above (nb01/nb02/nb03/nb28 fixes,
  test_agents.py fix, NUMBERS.md/plan.md updates), show the file list,
  stop for approval as always.
- Committed (`cab36c8`) and pushed.
- **torch installed, NB04 run for real.** Confirmed WSL2 has real GPU
  passthrough first (`nvidia-smi` inside WSL showed the desktop's RTX
  4060 Ti directly). Installed CUDA 12.1 torch into the WSL venv (two
  attempts hit transient network timeouts on different large CUDA
  sub-packages, same flakiness as the NASA downloads earlier — resolved
  by retrying with a longer `UV_HTTP_TIMEOUT`). Confirmed
  `torch.cuda.is_available()` is genuinely `True`, not a silent CPU
  fallback. Deliberately did not add torch to any `pyproject.toml` — it's
  workstation-only/optional by this project's own design (reduced-mode
  laptop shouldn't need a 2.5GB CUDA stack), so it stays an ad-hoc WSL
  install, documented in `plan.md` §12 so it isn't mistaken for a
  forgotten dependency later. Ran `nb04_cnn_rul.py` for real: RMSE=16.82
  cycles on FD001 — the first result in this program where a more
  complex model (1D-CNN) actually beat the simple sklearn baselines
  (17.58/18.66), measured rather than assumed. Recorded RMSE-only in
  `NUMBERS.md` (the notebook doesn't compute a NASA score). Full suite
  re-run: 60 passed, 0 failed.
- **Next**: stage and commit NUMBERS.md/plan.md/SESSION_LOG.md, show the
  file list, stop for approval as always.
- Committed (`afb0844`) and pushed.
- **Phase2 (GenAI + RAG) run for real: NB07-12.** All six notebooks ran
  clean on the first try via WSL2 — no code fixes needed, unlike phase1.
  NB07 validated all 18 corpus docs against schema (first automated
  confirmation the earlier RAG-corpus-deepening work is actually valid,
  not just plausible-looking). NB08/NB10 both correctly self-detected no
  local Ollama and fell back to their documented sandbox embedding/
  generation backends. NB09's hybrid retrieval hit@5 came back exactly
  1.0 — flagged per `NUMBERS.md`'s own stated rule rather than reported
  as a clean win: the 40-question eval set only tests the original 12 of
  18 corpus docs (zero coverage of the 6 docs added during deepening),
  and 18 total documents leaves little room for a real distractor.
  NB11's faithfulness figure (mean 0.98) hit the second of `plan.md` §6's
  four named RAG-corpus-review trigger points — checked against §6
  before recording it; decision was to record it but labelled clearly as
  a sandbox-only metric (the composer copies sentences straight from the
  cited chunk, so high lexical overlap is guaranteed by construction),
  so §6's actual blocking rule (no m4 paper/public claim before the
  user's own corpus review) isn't triggered by this specific number.
  NB12's comparison harness confirmed cnn1d's 16.82 RMSE is genuinely
  the best measured figure so far, and that the real models meaningfully
  beat trivial naive/linear baselines; foundation models (Chronos,
  TimesFM, Moirai) self-skipped as designed. Full detail, including a
  harmless-but-worth-knowing filesystem-glob-ordering note on NB12, in
  `plan.md` §13. Full suite: 60 passed, 0 failed, no repo code changed.
- **Next**: stage and commit NUMBERS.md/plan.md/SESSION_LOG.md, show the
  file list, stop for approval as always.
- Committed (`441935c`) and pushed.
- **Phase4 (agents + optimizer) run for real: NB19-24.** The
  "ghost-asset-99" real-data test-isolation bug (first found in
  `test_agents.py`) recurred twice more in this notebook chain's own
  duplicated pre-promotion code — NB20's decline demo, and NB23's eval
  harness, where it was actually worse: one of its three decline
  scenarios (`"not-an-asset"`, no digits) silently defaulted to unit 1
  via the lookup's own `or 1` fallback, meaning 2 of 3 decline scenarios
  would have silently broken without the fix. Fixed both the same way as
  before. Separately, NB22 (MCP server) hit a real major-version break:
  `mcp>=1.28.1` had no upper bound, so a fresh install resolved to mcp
  2.3.0, which dropped the entire decorator-based tool-registration API
  this notebook and its conversion target are built against (confirmed
  via the package's own error message naming the exact migration path).
  Chose to pin `mcp<2` rather than attempt a speculative rewrite against
  an unfamiliar v2 API — fixed in
  `modules/m5_agentic_orchestration/pyproject.toml`, then regenerated
  `uv.lock` with `uv lock` (safe — unlike `uv sync`, it never touches the
  installed environment or prunes other repos' packages). Confirmed
  consistent on both the WSL2 venv and the native Windows venv. Real
  results: NB21's scheduler scale check reproduced its own documented
  "honest finding" exactly (50 WOs/6 techs, FEASIBLE not OPTIMAL within
  budget); NB24 closed the full sense→detect→diagnose→prescribe→
  schedule→act loop for real — 2 alarms → 2 drafts → 2 approved → 2
  scheduled in 2.0s. Full detail in `plan.md` §14. Full suite after all
  fixes: 60 passed, 0 failed.
- **Next**: stage and commit NUMBERS.md/plan.md/SESSION_LOG.md plus the
  nb20/nb23/m5-pyproject/uv.lock fixes, show the file list, stop for
  approval as always.
- Committed (`46a0081`) and pushed.
- **Phase5 (MLOps + deploy) run for real: NB25-28 — completes a full
  real execution of all 22 notebooks across all five phases.** NB25's
  API layer ran clean, all 7 routes verified against real artifacts.
  NB26's promotion gate hit a legitimate (not a gate-logic bug) issue:
  its "worst candidate" pick from real accumulated MLflow history landed
  on NB04's real cnn1d run, which only logs RMSE (no nasa_score) — that
  correctly triggered the gate's missing-metric refusal, not the
  regression refusal the test specifically asserted. Fixed with a
  synthetic worse candidate, symmetric to the notebook's own existing
  synthetic "better" candidate. NB27's drift detection logic needed no
  fixes (0/10 false positives, 8/8 features caught on injected drift) —
  but found and fixed a latent crash risk via code tracing, not
  triggering it: its FD-selection glob could in principle pick a subset
  whose `feature_meta_*.json` doesn't exist (only NB02 ever writes one,
  only for FD001), which would crash, not just mis-select. NB28 surfaced
  two distinct findings: asked the user directly (rather than deciding
  alone) how to handle its known destructive NUMBERS.md-overwrite
  behavior, and implemented the answer — skip it — as a durable
  `REGENERATE_NUMBERS = False` guard in the notebook's own source, not a
  one-off skip. Separately, and unprompted, found that its regenerated
  `Dockerfile.api` had silently reverted two real Stage 3 fixes
  (`--system` on the uv install, direct `uvicorn` in `CMD` instead of
  `uv run`) — a real regression, fixed by correcting NB28's own embedded
  template and re-running to confirm the output now matches the already-
  correct committed file exactly. Full detail in `plan.md` §15. Full
  suite after all fixes: 60 passed, 0 failed.
- **Next**: stage and commit NUMBERS.md/plan.md/SESSION_LOG.md plus the
  nb26/nb27/nb28/QUICKSTART.md changes, show the file list, stop for
  approval as always.
- Committed (`7b0335f`) and pushed.
- **NUMBERS.md/NB28 schema reconciled, per explicit user instruction —
  and a real prior claim corrected in the process.** Added
  `aip_core.provenance` (self-stamping commit/device helper); taught
  `scripts/run_phase1_pipeline.py` and NB04 to write durable JSON
  artifacts (neither did before); rewrote NB28's generator to the full
  schema, reading every real artifact this program has produced and
  programmatically auto-flagging suspicious metrics instead of relying
  on a human to caption them by hand. While re-verifying reproducibility
  as part of this work, found NB04's CNN result was never actually
  reproducible (no seed set anywhere) — three reruns gave three
  different RMSEs (16.82, 15.68, 18.0). **This corrects the "CNN beats
  the baselines" claim made earlier this session**: once seeded
  (`torch.manual_seed(42)` + a seeded `DataLoader` generator, confirmed
  reproducible across two more runs), the CNN's real figure is 18.0,
  which does not beat gradient_boosting (17.58-17.59). Also found and
  fixed two more real bugs surfaced only by doing this for real: 
  `aip_core.device()` was being called from CPU-only sklearn code and
  wrongly reporting "GPU" once torch was installed for NB04's sake
  (fixed, plus corrected the already-written artifacts' mislabeled
  device field directly); and NB12's MLflow query had no `fd_set`
  filter, so after re-running every subset back to back it silently
  paired FD001's cnn1d result against FD004's baseline figures — an
  apples-to-oranges table that had looked plausible enough not to catch
  until this reconciliation's reproducibility re-checks forced a closer
  look. Full detail in `plan.md` §16. Sklearn baselines, by contrast,
  reproduced exactly across every rerun (`random_state=42` holding as
  designed) — useful confirmation they were never the source of the
  instability. Full suite after every fix: 60 passed, 0 failed.
  `NUMBERS.md` regenerated for real and spot-checked for internal
  consistency.
- Committed (`e34dbc5`) and pushed.
- **Note (2026-12-05): the "move to SIE's Phase 1" pointer above is now
  stale.** Work continued in SIE as planned and went further than this
  entry anticipated — SIE's own `SESSION_LOG.md` records all five of its
  phases (`01_instrument_health` through `05_reporting`) implemented and
  run for real on real TEP data, committed through `b21162e`. SIE's
  series is complete. AIP's own last real-data state remains exactly as
  recorded above (`e34dbc5`); nothing in this repo changed in the
  interim. The next unstarted work across all three repos is AEE's
  `01_reliability_baseline` — see AEE's `plan.md` §6 and `CLAUDE.md`.
- **Note (2026-12-10): the pointer above is now stale too.** AEE went on to complete
  its entire 5-phase series (`01_reliability_baseline` through `05_agent_reporting`,
  committed through `22c1403`) plus a follow-up real-LLM integration for its agent
  phase — see AEE's own `plan.md` §7-§12 and `NUMBERS.md` for the full real-data
  record. **All three repos in this series (AIP, SIE, AEE) have now completed their
  full charter-defined phase sequences.** AIP's own last real-data state remains
  exactly as recorded above (`e34dbc5`); nothing in this repo changed in the interim.
  The one remaining open item across the whole series is AIP's own RAG corpus review
  (see `plan.md` §6 — deferred by the user until all three projects were built; that
  condition is now met). This session worked primarily from
  `c:\vscode_hywork\dsml_projects` on a machine named `sumedh_laptop` — a separate clone
  location, not the one `CLAUDE.md`'s WSL2 section documents. **Confirmed directly with
  the user, not assumed**: the Desktop machine's repos live at the originally-documented
  `O:\my_workspace\projects\...` (matching this file's own Stage 0/1 archive paths from
  2026-11-30 and `CLAUDE.md`'s WSL2 `cd /mnt/o/my_workspace/projects/...` line exactly)
  — that section needs no path fix for Desktop's sake; this laptop was simply the odd
  one out with its own separate location. The shared venv (`aip_aee_sie_venv/`,
  gitignored) and any local LLM setup (Ollama, AEE's local `.env`) are machine-local
  either way and will need to be rebuilt on Desktop, not pulled via git — see AEE's
  `CLAUDE.md` Environment section for what that needs.
- **RAG corpus review, resolved (2026-12-12).** Per the user's own standing condition
  ("build all three projects first, then circle back"), now met: AEE and SIE both
  complete, AIP's own RAG eval-set coverage gap closed (2026-12-10). The user reviewed
  all 18 `data/corpus/` documents directly, one at a time, in the order presented, and
  approved every one as-is — none needed a rewrite, including the three standard
  summaries the user's own field knowledge was specifically needed to clear on
  paraphrasing distance. Flipped each doc's `review_status` accordingly and re-ran
  `nb07_corpus_build.py` for real to confirm 0 of 18 still flagged DRAFT. Updated
  `plan.md` §6 and `docs/LIMITATIONS.md` to record the resolution and lift the standing
  "no public claim about m4 quality" block this review existed to gate. This was the
  last open item across the entire three-repo program.
- **Presentation deck, plus three honesty fixes to the repo's own documentation
  (2026-12-13).** Built a 56-slide deck covering all three projects for a non-specialist
  audience and saved it locally at `docs/presentation/` (`deck.html` is self-contained —
  open it directly; `speaker-notes.md` and `source/` alongside). 28 of the original 42
  slides overflowed the 824px usable slide height; on the user's instruction the dense
  ones were split rather than trimmed, so nothing they asked for was cut. Two real CSS
  defects fixed on the way (`.footer` absolutely positioned with no positioned ancestor;
  `.flag`/`.panel` siblings with no paragraph gap), and two wrong figures caught in my
  own slides by re-deriving every number from the three `NUMBERS.md` files — a CNN seed
  spread upper bound that was never measured, and an "accuracy" that was really a class
  balance. `plan.md` §18.
- **Ruff restored to genuinely clean (2026-12-13).** Three pre-existing errors turned out
  to be a symptom: ruff could not see `aip_*` as first-party (packages live in
  `modules/*/src`, not `./src`), so its own proposed fix for `graph.py` was *wrong* and
  the hand-written grouping was right. One `[tool.ruff.lint.isort] known-first-party`
  block fixed it — and expanded the finding from 3 errors to 19, the other 16 having been
  masked by consistent mis-grouping. `plan.md` §19.
- **NB28's `NUMBERS.md` header de-staled, and a wrong figure found doing it
  (2026-12-13).** The file still said the RAG review was deferred and barred its rows
  from any publication — false since `d771e10`. Fixed at the source (the generator's
  template) and verified byte-identical to the live file, so a future run is a no-op.
  While reading the template, found the 1D-CNN's unseeded range given as "15.68-18.66",
  where **18.66 is random_forest's FD003 figure** — another model's score borrowed as the
  CNN's own upper bound. Corrected to 15.68-18.00. `plan.md` §20.
- **`NUMBERS.md` is no longer machine-regenerated (2026-12-13).** The user's decision,
  closing §20's open question. Running the replacement *measured* the trap rather than
  arguing it: the generator reaches 14 figures while the file holds 15 rows, so one run
  of the old code — every artifact present — would have deleted the curated superseded
  RAG row. NB28 now reports instead of writing, with deliberately no flag to turn writing
  back on; `NUMBERS.md`'s md5 was verified unchanged by a real end-to-end run.
  `plan.md` §22.
- **README said the opposite of the truth (2026-12-13).** Asked how to present these
  projects, checked what a visitor reads first: this repo's status section said
  *"Rebuilding. No figure has been measured on real data in this repo yet."* There are 15
  measured rows. `docs/research/REPRODUCE.md` opened with the same claim. Both rewritten
  around what was actually built, including that the CNN **does not** beat the baseline.
  Three errors in my own replacement text were caught before committing, the worst being
  the synthetic CP-SAT scale check listed under a "real C-MAPSS data" heading — exactly
  the provenance error standing rule 1 exists to prevent. `plan.md` §21.
- **IMS bearing data is out of scope for this repo, permanently (2026-12-13).** The repo
  owner's decision: that work belongs to a separate project. Every status summary since §9
  carried it as "parked" or "deferred", which implied a trigger condition that would
  eventually fire — there is none. `docs/DATA.md` and §8 now describe it as a scope
  decision. Nothing changes in code: no notebook ever read real IMS data, and every
  run-to-failure signal here is synthetic and labelled so. The dataset stays in the ledger
  (its download provenance is a real finding worth keeping) and the 1,061.9 MB in
  gitignored `data/` is left alone — deleting it is the owner's call, not a tidy-up.
  `plan.md` §23.
- **The test suite was quietly littering the repo (2026-12-13).** Asked to find duplicate
  output folders and regenerate one clean copy: there are none, and no re-run was needed.
  But `mlruns/` held 96 artifact directories against 24 logged runs — **76 orphans**, 24 of
  them created that same day. Cause found by measurement, not inference:
  `test_models.py` set a temp SQLite tracking db but not the artifact root, so MLflow wrote
  artifacts into the repo and pytest then deleted the db that referenced them — two strays
  per run, accumulating forever. Fixed in the test only (`monkeypatch.chdir`), because in a
  real notebook run that location is correct; a guard now fails the test if it returns, and
  the guard was checked by disabling the fix and watching it fail. 80 orphans deleted, the
  20 live ones kept and verified through MLflow's own client. Also corrects an earlier
  claim made in conversation that `mlruns/` was a rival store whose deletion would lose run
  records — it holds no run records at all. `plan.md` §24.
- **The deck had drifted from the repos (2026-12-13).** Asked what was done and what was
  pending, and re-audited instead of repeating the previous answer. Everything inside the
  three repos is finished — but the presentation deck, committed five commits earlier, had
  four wrong figures and one stale statement. Two of the four (decision records, measured
  figures) were **wrong when written**, not merely stale, so the deck README's claim that
  every figure was checked at build time did not hold; that sentence now says what actually
  happened. The stale statement described the unused bearing dataset as a deferral, which
  §23 had already made permanent everywhere except here. Each corrected figure was
  re-derived from the repos: 184 tests, 18 decision records, 46 measured figures.
  Also closed a tooling gap the README had been promising: `build_deck.py` and
  `measure_slides.py` are now committed. The build script was proved by round-trip — it
  reproduced the committed `deck.html` byte-identically before being used to make a new
  one — and the height checker caught my own reworded paragraph pushing a slide from 768px
  to 810px, which was then tightened back to 768. Both the committed copy and the
  published artifact were updated. `plan.md` §25.
- **Next**: nothing pending in this repo, and nothing pending across the program. Do not
  raise IMS bearing data again.
