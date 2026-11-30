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
