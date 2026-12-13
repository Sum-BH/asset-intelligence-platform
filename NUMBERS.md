# NUMBERS.md — measured platform figures

No claim enters this file without the exact command, commit hash, and device
that produced it. Every row must be labeled by provenance: `synthetic` (proves
a code path, not accuracy) | `public-real` (measured on real public data) |
`not-yet-run`. A metric that comes out exactly `1.0` is treated as suspected
leakage or a trivially easy eval set until proven otherwise, and is reported as
such, not quietly accepted (see the RAG retrieval rows, where that rule was
applied and then vindicated).

**This file is hand-maintained.** It used to be regenerated wholesale by
`notebooks/phase5/nb28_deploy_quickstart.py` on every run. That was stopped on
2026-12-13 (`plan.md` §22): the file had come to hold curated history no
generator can reconstruct — most clearly the superseded 12-doc RAG retrieval row
kept beside the expanded 18-doc one, which together record a real before/after —
and any run on a machine missing some artifacts would have silently deleted rows.
That notebook now reads every artifact, rebuilds the same figures, re-applies the
`1.0` rule and **reports**: it prints which measurements are already here, which
are new or changed, and the exact row to paste for anything missing. It cannot
write to this file. A figure is here because a person put it here, and this
header has one copy, not two to keep in step.

**RAG-corpus review: complete (2026-12-12).** Several rows below (RAG
retrieval, RAG report faithfulness) are measured against a self-authored
corpus that began as assistant-drafted DRAFT content. All 18 documents were
reviewed and approved by the repo owner on 2026-12-12 (commit `d771e10`) and
now carry `review_status: REVIEWED`. The standing bar on using these rows in
a paper, publication or public write-up is therefore lifted — see AIP's
`plan.md` §6 for the original instruction and how it was resolved.

| Metric | Value | Dataset | Provenance | Command | Commit | Device |
|---|---|---|---|---|---|---|
| RUL RMSE (best baseline, standalone script) | gradient_boosting, RMSE=17.59 cycles, NASA score=882.0 | C-MAPSS FD001, RUL cap=125 | public-real | `python3 scripts/run_phase1_pipeline.py --dataset real --fd FD001` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL RMSE (best baseline, standalone script) | random_forest, RMSE=17.64 cycles, NASA score=2419.2 | C-MAPSS FD002, RUL cap=125 | public-real | `python3 scripts/run_phase1_pipeline.py --dataset real --fd FD002` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL RMSE (best baseline, standalone script) | gradient_boosting, RMSE=17.14 cycles, NASA score=1076.9 | C-MAPSS FD003, RUL cap=125 | public-real | `python3 scripts/run_phase1_pipeline.py --dataset real --fd FD003` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL RMSE (best baseline, standalone script) | gradient_boosting, RMSE=19.02 cycles, NASA score=2616.0 | C-MAPSS FD004, RUL cap=125 | public-real | `python3 scripts/run_phase1_pipeline.py --dataset real --fd FD004` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL RMSE (best baseline, notebook pipeline) | gradient_boosting, RMSE=17.58 cycles, NASA score=879.6 | C-MAPSS FD001, RUL cap=125 | public-real | `nb01_ingest_eda.py -> nb02_features.py -> nb03_baselines_mlflow.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL RMSE (1D-CNN) | cnn1d, RMSE=18.00 cycles (torch.manual_seed(42) fixed 2026-11-30 -- unseeded runs varied 15.68-18.00; see plan.md §16) | C-MAPSS FD001, 30-cycle window, 30 epochs | public-real | `notebooks/phase1/nb04_cnn_rul.py (jupytext --execute)` | 7b0335f | GPU, NVIDIA GeForce RTX 4060 Ti via WSL2 CUDA passthrough |
| RAG retrieval (hybrid, BM25+dense RRF) — original 12-doc eval set | hit@5=1.0, MRR=0.871 (dense-only: hit@5=0.95, MRR=0.796) **hit@5=1.0 auto-flagged per this file's own rule above: 18-doc corpus, eval set covers only 12 of 18 docs -- see plan.md §13** | data/corpus/ (40-question eval set) | public-real-for-retrieval-mechanics, not evidence of production-grade retrieval quality | `nb07_corpus_build.py -> nb08_embed_index.py -> nb09_retrieval_eval.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RAG retrieval (hybrid, BM25+dense RRF) — expanded 18-doc eval set, gap closed | hit@5=0.983 (57/58), MRR=0.868 (dense-only: hit@5=0.948, MRR=0.816). **The flag above was confirmed real, not assumed**: adding 18 eval questions covering the 6 previously-untested docs dropped hit@5 from 1.0 to 0.983. Exact miss identified: "why balancing doesn't fix a vibration problem" (expecting `heur-vib-0014`) returned 5 unrelated docs -- a real limitation of the deterministic `sandbox/hashing-768` fallback backend on abstractly-phrased queries with no literal keyword overlap, not a corpus or `retrieve()` bug. See plan.md §17 | data/corpus/ (58-question eval set, all 18 docs covered) | public-real-for-retrieval-mechanics, not evidence of production-grade retrieval quality | `nb09_retrieval_eval.py (jupytext --execute)` | 822f249 | CPU, WSL2 Ubuntu on desktop |
| RAG report faithfulness | mean=0.98 (lexical-grounding-v1). **Sandbox metric, not a real faithfulness measurement — see plan.md §13: the composer copies sentences straight from the cited chunk, so high lexical overlap is guaranteed by construction, not evidence of faithful generation.** | data/corpus/ (18 docs, DRAFT review status) | synthetic-by-construction, not a real faithfulness measurement | `nb10_report_generator.py -> nb11_faithfulness_eval.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| RUL comparison harness (foundation-model spike) | phase1/gradient_boosting RMSE=17.59/NASA=882.0; phase1/cnn1d RMSE=18.0; phase1/random_forest RMSE=18.66/NASA=1181.7; naive-constant-62.5 RMSE=41.82/NASA=5569.7; linear-drift-extrapolation RMSE=54.64/NASA=399542.8 (best: phase1/gradient_boosting). Foundation models (Chronos/TimesFM/Moirai) self-skipped. | C-MAPSS FD001, same features/labels as NB03 | public-real (baselines); not-yet-run (foundation models) | `nb12_spike_ts_foundation.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| Agent eval harness | 10 scenarios, groundedness=1.0, evidence_consistency=1.0, 3 declines (small, hand-curated set -- not a large benchmark; exact 1.0s here are expected, not suspicious, unlike the retrieval row above) | 10 hand-authored scenarios against real asset ids | public-real | `nb19_tools.py -> nb20_agent_graph.py -> nb23_eval_harness.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| CP-SAT scheduler scale check | 50 work orders / 6 technicians: FEASIBLE in 10.01s, optimality proven: False (documented, expected behavior) | synthetic work orders (demo scheduling problem) | synthetic | `nb21_scheduler.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| End-to-end demo loop closure | 2 alarms -> 2 drafts -> 2 scheduled (OPTIMAL); 2.0s wall time | real DuckDB cycles + real corpus + real CP-SAT solve | public-real | `nb24_end_to_end_demo.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| Model registry promotion gate | 5 ledger events, 2 refusals, 3 promotions -- regression refusal, missing-reason refusal, and improvement acceptance all exercised against real MLflow runs | real MLflow runs (aip/m2/rul-cmapss) + 1 synthetic regressed candidate | public-real (gate exercise); synthetic (one candidate, see plan.md §15) | `nb26_registry_promotion.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
| Drift monitoring (PSI + prediction KS) | stationary FP rate=0.0; 8 alerts on injected drift; detection latency=1 window(s); 9 alerts persisted to DuckDB | C-MAPSS real features (reference) + synthetic drift injection (test batches) | public-real (reference); synthetic (injected drift, by design) | `nb27_drift_monitoring.py (jupytext --execute)` | 7b0335f | CPU, WSL2 Ubuntu on desktop |
