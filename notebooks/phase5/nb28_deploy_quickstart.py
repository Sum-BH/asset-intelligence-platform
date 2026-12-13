# %% [markdown]
# # NB28 — One-Command Deploy + 15-Minute Quickstart (R37, R38)
# Generates the full-stack compose file (all profiles), the API Dockerfile, the
# quickstart doc, and NUMBERS.md — the consolidated measured figures that the business
# case must trace to. Verified: compose YAML parses with every expected service, the
# quickstart's asserted commands all exist in the Makefile, NUMBERS.md is populated
# from real artifacts. Target: `aip_serve/deploy.py` + deploy/.

# %%
import json
from pathlib import Path

import yaml

REPO = Path("../..")
DATA = REPO / "data"

# %% [markdown]
# ## 1. Full-stack compose (extends the Phase-0 baseline with the API)

# %%
compose = yaml.safe_load((REPO / "deploy/docker/docker-compose.yml").read_text())
compose["services"]["api"] = {
    "build": {"context": "../..", "dockerfile": "deploy/docker/Dockerfile.api"},
    "container_name": "aip-api",
    "environment": ["AIP_API_KEY=${AIP_API_KEY:-local-dev-key}",
                    "AIP_MLFLOW_TRACKING_URI=http://mlflow:5000",
                    "AIP_QDRANT_URL=http://qdrant:6333"],
    "ports": ["8000:8000"],
    "volumes": ["../../data:/app/data"],
    "depends_on": ["mlflow"],
    "restart": "unless-stopped",
}
# activate every profile service by default in the full-stack file
for svc in ("qdrant", "redpanda"):
    compose["services"][svc].pop("profiles", None)
full = REPO / "deploy/docker/docker-compose.full.yml"
full.write_text(yaml.safe_dump(compose, sort_keys=False))

parsed = yaml.safe_load(full.read_text())
expected = {"postgres", "mlflow", "qdrant", "redpanda", "api"}
assert set(parsed["services"]) == expected, parsed["services"].keys()
assert "8000:8000" in parsed["services"]["api"]["ports"]
assert all("profiles" not in s for s in parsed["services"].values())
print("compose.full:", sorted(parsed["services"]))

# Dependency install here matches the program's hard rule: uv pip install -e per
# workspace member, never `uv sync` (see Makefile's `setup:` target for the same fix).
# --system: the container has no activated venv, so uv must install into the
# system interpreter directly, not look for (or silently create) a .venv.
# CMD runs uvicorn directly, not via `uv run` -- with packages installed
# --system, `uv run` would try to resolve/sync a project venv that was
# deliberately never created here, re-introducing the uv-sync-ish behavior
# this install step exists to avoid. This template previously regenerated
# a stale version missing both fixes (found 2026-11-30 by actually running
# this notebook and diffing its output against the already-corrected file).
(REPO / "deploy/docker/Dockerfile.api").write_text('''\
FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir uv
COPY pyproject.toml ./
COPY shared ./shared
COPY modules ./modules
RUN uv pip install --system -e shared/aip_core \\
    -e modules/m1_data_engineering \\
    -e modules/m2_signal_intelligence \\
    -e modules/m4_genai_rag \\
    -e modules/m5_agentic_orchestration \\
    -e modules/m6_mlops_deployment
COPY . .
EXPOSE 8000
CMD ["uvicorn", "aip_serve.api:app", "--host", "0.0.0.0", "--port", "8000"]
''')

# %% [markdown]
# ## 2. NUMBERS.md — every measured figure, traced to its artifact
#
# **Schema reconciled 2026-11-30** (`plan.md` §16, done at the user's explicit
# instruction, not assumed). This generator now: (a) uses the fuller schema
# (`Metric | Value | Dataset | Provenance | Command | Commit | Device`) that
# was previously only maintained by hand, (b) reads the standalone script's
# per-FD results too (`scripts/run_phase1_pipeline.py` now self-stamps a
# `pipeline_best_{FD}.json`, added in the same pass), and (c) auto-flags
# suspicious metrics -- an exact `1.0` (this file's own stated rule, below)
# and sandbox-only generators -- programmatically instead of relying on a
# human to notice and caption them by hand every time this re-runs.
# `REGENERATE_NUMBERS` is `True` again now that the schema actually matches;
# this was `False` for one pass specifically because it didn't.

# %%
import subprocess

# WARNING: this generator REWRITES NUMBERS.md wholesale from the artifacts
# present at run time. NUMBERS.md currently also holds manually-retained rows
# that this generator does not emit -- notably the superseded 12-doc RAG
# retrieval row kept beside the expanded 18-doc one (plan.md §17), which
# records a real before/after. A regeneration on a machine missing some
# artifacts will silently drop rows. Check `git diff NUMBERS.md` after running.
REGENERATE_NUMBERS = True
CPU_DEVICE = "CPU, WSL2 Ubuntu on desktop"


def read(name):
    p = DATA / "processed" / name
    return json.loads(p.read_text()) if p.exists() else {}


def gen_commit() -> str:
    """Commit this NUMBERS.md snapshot is current as of -- a per-row commit
    would need every upstream notebook to self-stamp one (most don't); this
    whole-table regeneration model matches this notebook's own re-emit-every-
    run design better than per-measurement precision would."""
    try:
        out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO,
                             capture_output=True, text=True, timeout=5, check=True)
        return out.stdout.strip() or "unknown"
    except Exception:
        return "unknown"


GEN_COMMIT = gen_commit()
rows = []  # (metric, value, dataset, provenance, command, commit, device)

# -- Phase 1: standalone script, one real row per FD subset it's been run on --
for p in sorted(DATA.glob("processed/pipeline_best_FD*.json")):
    r = json.loads(p.read_text())
    rows.append((
        "RUL RMSE (best baseline, standalone script)",
        f"{r['best_model']}, RMSE={r['rmse']:.2f} cycles, NASA score={r['nasa_score']:.1f}",
        f"C-MAPSS {r['fd_set']}, RUL cap={r['rul_cap']}", r["dataset"],
        r["command"], r.get("commit", GEN_COMMIT), r.get("device", CPU_DEVICE)))

# -- Phase 1: notebook pipeline (NB01-03) --
best = read("nb03_best.json")
if best:
    # fd_set added 2026-11-30 so this never hardcodes a stale provenance
    # claim -- "FD00S" is NB01's synthetic placeholder; anything else
    # (FD001-FD004) is real C-MAPSS.
    fd = best.get("fd_set", "unknown")
    prov = "synthetic" if fd == "FD00S" else "public-real"
    rows.append((
        "RUL RMSE (best baseline, notebook pipeline)",
        f"{best['best_model']}, RMSE={best['rmse']:.2f} cycles, "
        f"NASA score={best.get('nasa_score', float('nan')):.1f}",
        f"C-MAPSS {fd}, RUL cap=125", prov,
        "nb01_ingest_eda.py -> nb02_features.py -> nb03_baselines_mlflow.py (jupytext --execute)",
        GEN_COMMIT, CPU_DEVICE))

# -- Phase 1: 1D-CNN --
cnn = read("nb04_cnn.json")
if cnn:
    rows.append((
        "RUL RMSE (1D-CNN)",
        f"cnn1d, RMSE={cnn['rmse']:.2f} cycles (torch.manual_seed(42) fixed "
        f"2026-11-30 -- unseeded runs varied 15.68-18.00; see plan.md §16)",
        f"C-MAPSS {cnn['fd_set']}, {cnn['window']}-cycle window, {cnn['epochs']} epochs",
        "public-real", cnn["command"], cnn.get("commit", GEN_COMMIT),
        cnn.get("device", CPU_DEVICE)))

# -- Phase 2: RAG retrieval -- auto-flag an exact 1.0 per this file's own rule --
ret = read("retrieval_metrics.json")
if ret:
    hit5 = ret["hybrid"]["hit@5"]
    flagged = hit5 == 1.0
    note = (" **hit@5=1.0 auto-flagged per this file's own rule above: an exact 1.0 "
            "is treated as a suspected-leakage or trivially-easy eval set until "
            "proven otherwise -- see plan.md §13 and §17**"
            if flagged else "")
    rows.append((
        "RAG retrieval (hybrid, BM25+dense RRF)",
        f"hit@5={hit5}, MRR={ret['hybrid']['mrr']} (dense-only: "
        f"hit@5={ret['dense_only']['hit@5']}, MRR={ret['dense_only']['mrr']}){note}",
        f"data/corpus/ ({ret['n_eval']}-question eval set)",
        "public-real-for-retrieval-mechanics, not evidence of production-grade "
        "retrieval quality" if flagged else "public-real",
        "nb07_corpus_build.py -> nb08_embed_index.py -> nb09_retrieval_eval.py (jupytext --execute)",
        GEN_COMMIT, CPU_DEVICE))

# -- Phase 2: report faithfulness -- auto-flag sandbox-only generation --
fai = read("faithfulness_scores.json")
if fai:
    # faithfulness_scores.json doesn't record which generator backend produced
    # the report it scored. Always sandbox today -- no Ollama server has run
    # anywhere in this program yet -- but this can't detect the day that
    # changes; revisit then rather than trusting this flag blindly forever.
    rows.append((
        "RAG report faithfulness",
        f"mean={fai['mean']} ({fai['metric']}). **Sandbox metric, not a real "
        f"faithfulness measurement — see plan.md §13: the composer copies "
        f"sentences straight from the cited chunk, so high lexical overlap is "
        f"guaranteed by construction, not evidence of faithful generation.**",
        "data/corpus/ (18 docs, DRAFT review status)",
        "synthetic-by-construction, not a real faithfulness measurement",
        "nb10_report_generator.py -> nb11_faithfulness_eval.py (jupytext --execute)",
        GEN_COMMIT, CPU_DEVICE))

# -- Phase 2: foundation-model comparison harness --
spike = read("nb12_spike_results.json")
if spike:
    best_name = min(spike["results"], key=lambda k: spike["results"][k]["rmse"])
    rows.append((
        "RUL comparison harness (foundation-model spike)",
        "; ".join(f"{k} RMSE={v['rmse']}"
                  + (f"/NASA={v['nasa']}" if v["nasa"] == v["nasa"] else "")  # NaN-safe
                  for k, v in sorted(spike["results"].items(), key=lambda kv: kv[1]["rmse"]))
        + f" (best: {best_name}). Foundation models (Chronos/TimesFM/Moirai) self-skipped.",
        f"C-MAPSS {spike['fd_set']}, same features/labels as NB03",
        "public-real (baselines); not-yet-run (foundation models)",
        "nb12_spike_ts_foundation.py (jupytext --execute)", GEN_COMMIT, CPU_DEVICE))

# -- Phase 4: agent eval harness --
ev = read("nb23_eval_baseline.json").get("summary", {})
if ev:
    rows.append((
        "Agent eval harness", f"{ev['n_scenarios']} scenarios, groundedness="
        f"{ev['groundedness']}, evidence_consistency={ev['evidence_consistency']}, "
        f"{ev['declines']} declines (small, hand-curated set -- not a large "
        f"benchmark; exact 1.0s here are expected, not suspicious, unlike the "
        f"retrieval row above)",
        "10 hand-authored scenarios against real asset ids", "public-real",
        "nb19_tools.py -> nb20_agent_graph.py -> nb23_eval_harness.py (jupytext --execute)",
        GEN_COMMIT, CPU_DEVICE))

# -- Phase 4: CP-SAT scheduler scale check --
sch = read("nb21_schedule.json")
if sch:
    rows.append((
        "CP-SAT scheduler scale check",
        f"{sch['scale']['n']} work orders / 6 technicians: {sch['scale']['status']} "
        f"in {sch['scale']['seconds']}s, optimality proven: "
        f"{sch['scale']['optimality_proven']} (documented, expected behavior)",
        "synthetic work orders (demo scheduling problem)", "synthetic",
        "nb21_scheduler.py (jupytext --execute)", GEN_COMMIT, CPU_DEVICE))

# -- Phase 4: end-to-end demo loop closure --
demo = read("nb24_demo_audit.json")
if demo:
    rows.append((
        "End-to-end demo loop closure",
        f"{len(demo['alarms'])} alarms -> {len(demo['work_orders'])} drafts -> "
        f"{len(demo['schedule'])} scheduled ({demo['solver_status']}); "
        f"{demo['elapsed_seconds']}s wall time",
        "real DuckDB cycles + real corpus + real CP-SAT solve", "public-real",
        "nb24_end_to_end_demo.py (jupytext --execute)", GEN_COMMIT, CPU_DEVICE))

# -- Phase 5: model registry promotion gate --
led = read("promotion_ledger.json")
if led:
    refusals = sum(e["decision"] == "refused" for e in led["events"])
    promos = sum(e["decision"] == "promoted" for e in led["events"])
    rows.append((
        "Model registry promotion gate",
        f"{len(led['events'])} ledger events, {refusals} refusals, {promos} "
        f"promotions -- regression refusal, missing-reason refusal, and "
        f"improvement acceptance all exercised against real MLflow runs",
        "real MLflow runs (aip/m2/rul-cmapss) + 1 synthetic regressed candidate",
        "public-real (gate exercise); synthetic (one candidate, see plan.md §15)",
        "nb26_registry_promotion.py (jupytext --execute)", GEN_COMMIT, CPU_DEVICE))

# -- Phase 5: drift monitoring --
dr = read("nb27_drift.json")
if dr:
    rows.append((
        "Drift monitoring (PSI + prediction KS)",
        f"stationary FP rate={dr['false_positive_rate_stationary']}; "
        f"{dr['drift_alerts']} alerts on injected drift; detection latency="
        f"{dr['detection_latency_windows']} window(s); "
        f"{dr['alerts_persisted']} alerts persisted to DuckDB",
        "C-MAPSS real features (reference) + synthetic drift injection (test batches)",
        "public-real (reference); synthetic (injected drift, by design)",
        "nb27_drift_monitoring.py (jupytext --execute)", GEN_COMMIT, CPU_DEVICE))

md = ["# NUMBERS.md — measured platform figures", "",
      "No claim enters this file without the exact command, commit hash, and device",
      "that produced it. Every row must be labeled by provenance: `synthetic` (proves",
      "a code path, not accuracy) | `public-real` (measured on real public data) |",
      "`not-yet-run`. A metric that comes out exactly `1.0` is treated as suspected",
      "leakage or a trivially easy eval set until proven otherwise, and is reported as",
      "such, not quietly accepted -- enforced programmatically by this generator where",
      "it can be (see the RAG retrieval row), not just stated as a rule.", "",
      "This file is regenerated by `notebooks/phase5/nb28_deploy_quickstart.py`, which",
      "always re-emits this header before the table on every run — so it never",
      "silently loses this rule even after a real execution appends rows.", "",
      "**RAG-corpus review: complete (2026-12-12).** Several rows below (RAG",
      "retrieval, RAG report faithfulness) are measured against a self-authored",
      "corpus that began as assistant-drafted DRAFT content. All 18 documents were",
      "reviewed and approved by the repo owner on 2026-12-12 (commit `d771e10`) and",
      "now carry `review_status: REVIEWED`. The standing bar on using these rows in",
      "a paper, publication or public write-up is therefore lifted — see AIP's",
      "`plan.md` §6 for the original instruction and how it was resolved.",
      "", "| Metric | Value | Dataset | Provenance | Command | Commit | Device |",
      "|---|---|---|---|---|---|---|"]
md += [f"| {a} | {b} | {c} | {d} | `{e}` | {f} | {g} |" for a, b, c, d, e, f, g in rows]
print(f"NUMBERS.md generator collected {len(rows)} rows from real artifacts "
      f"(write {'ENABLED' if REGENERATE_NUMBERS else 'skipped'})")
assert len(rows) >= 5, "generator too sparse — run earlier phase notebooks first"
if REGENERATE_NUMBERS:
    (REPO / "NUMBERS.md").write_text("\n".join(md) + "\n")
    print(f"NUMBERS.md: {len(rows)} measured figures written")

# %% [markdown]
# ## 3. Quickstart — commands must actually exist

# %%
quick = '''# 15-Minute Quickstart

## Prerequisites
Docker, [uv](https://docs.astral.sh/uv/), and (for local LLM features) Ollama.

## 1. Install and verify (3 min)
```bash
make setup          # create venv, install the uv workspace
make test           # module tests
make smoke          # environment readiness check
```

## 2. Start services (2 min)
```bash
make up             # MLflow (:5000) + Postgres
make up-full        # everything: + Qdrant, Redpanda, API (:8000)
curl localhost:8000/health
```

## 3. Run a phase notebook chain (10 min)
```bash
make data                       # download public datasets
make nb-exec PHASE=phase1       # ingestion -> features -> models -> diagnosis
make nb-exec PHASE=phase2       # corpus -> chunking -> retrieval -> reports
make nb-exec PHASE=phase4       # tools -> agent -> optimizer -> MCP -> demo
make nb-exec PHASE=phase5       # API -> registry promotion -> drift -> deploy
```

## 4. See the loop close
```bash
make demo           # NB24: alarms -> drafts -> approval -> optimal schedule
```

All datasets are public; no proprietary data is used anywhere in this project.
'''
(REPO / "docs/QUICKSTART.md").write_text(quick)

makefile = (REPO / "Makefile").read_text()
needed = ["setup:", "test:", "smoke:", "up:", "up-full:", "data:", "nb-exec:", "demo:"]
missing = [t for t in needed if t not in makefile]
if missing:
    extra = "\nup-full:          ## Start the full stack (all services + API)\n" \
            "\tdocker compose -f deploy/docker/docker-compose.full.yml up -d\n" \
            "\ndemo:             ## Run the end-to-end loop demo (NB24)\n" \
            "\tcd notebooks/phase4 && uv run jupytext --to ipynb --set-kernel python3 " \
            "--execute nb24_end_to_end_demo.py\n"
    (REPO / "Makefile").write_text(makefile + extra)
    makefile = (REPO / "Makefile").read_text()
still = [t for t in needed if t not in makefile]
print("quickstart targets present:", [t.rstrip(':') for t in needed])
assert not still, f"quickstart references missing targets: {still}"

json.dump({"services": sorted(parsed["services"]), "numbers_rows": len(rows),
           "quickstart_targets": needed},
          open(DATA / "processed/nb28_deploy.json", "w"), indent=1)
print("NB28 complete.")
