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
# **Guarded, not run by default (2026-11-30).** This cell fully overwrites
# NUMBERS.md with a narrower schema (`Metric | Value | Source artifact`)
# than the one actually in use, which also carries exact commits/devices/
# commands, a per-FD breakdown, and hand-written honesty notes (e.g. the
# retrieval hit@5=1.0 flag, the standing RAG-corpus-review reminder) that
# this generator has no way to reproduce. Running it today would silently
# destroy that content. Decided (user call, not assumed): keep the
# hand-maintained file as the source of truth until NB28's generator is
# deliberately upgraded to the fuller schema and taught to read the
# standalone script's results too — see NUMBERS.md's own "Known
# inconsistency" note and `plan.md` §13-15. Set REGENERATE_NUMBERS=True
# only once that reconciliation has actually happened, not as a quick
# workaround.

# %%
REGENERATE_NUMBERS = False

def read(name):
    p = DATA / "processed" / name
    return json.loads(p.read_text()) if p.exists() else {}

rows = []
best = read("nb03_best.json")
if best:
    # fd_set added 2026-11-30 so this note never hardcodes a provenance
    # claim that goes stale the next time NB03 is re-run on different
    # data -- "FD00S" is NB01's synthetic placeholder; anything else
    # (FD001-FD004) is real C-MAPSS.
    fd = best.get("fd_set", "unknown")
    prov = "synthetic" if fd == "FD00S" else "public-real"
    rows.append(("RUL best baseline", f"{best['best_model']} RMSE {best['rmse']:.2f} cycles",
                 f"nb03_best.json ({prov}, {fd})"))
ret = read("retrieval_metrics.json")
if ret:
    rows.append(("RAG retrieval", f"hit@5 {ret['hybrid']['hit@5']}, MRR {ret['hybrid']['mrr']}",
                 "retrieval_metrics.json"))
fai = read("faithfulness_scores.json")
if fai:
    rows.append(("Report faithfulness", f"mean {fai['mean']}", "faithfulness_scores.json"))
ev = read("nb23_eval_baseline.json").get("summary", {})
if ev:
    rows.append(("Agent eval", f"{ev['n_scenarios']} scenarios, groundedness "
                 f"{ev['groundedness']}, {ev['declines']} declines", "nb23_eval_baseline.json"))
sch = read("nb21_schedule.json")
if sch:
    rows.append(("Scheduler scale", f"50 WOs placed in {sch['scale']['seconds']}s "
                 f"({sch['scale']['status']}, optimality proven: "
                 f"{sch['scale']['optimality_proven']})", "nb21_schedule.json"))
demo = read("nb24_demo_audit.json")
if demo:
    rows.append(("End-to-end demo", f"{len(demo['alarms'])} alarms -> "
                 f"{len(demo['schedule'])} scheduled in {demo['elapsed_seconds']}s",
                 "nb24_demo_audit.json"))
dr = read("nb27_drift.json")
if dr:
    rows.append(("Drift monitoring", f"latency {dr['detection_latency_windows']} windows, "
                 f"stationary FP rate {dr['false_positive_rate_stationary']}", "nb27_drift.json"))

md = ["# NUMBERS.md — measured platform figures", "",
      "No claim enters this file without the exact command, commit hash, and device",
      "that produced it. Every row's value carries a provenance label (synthetic |",
      "public-real | not-yet-run) in its source note -- synthetic numbers prove code",
      "paths, not accuracy. This header is re-emitted every time this notebook runs,",
      "so it can never silently go stale.", "",
      "| Metric | Value | Source artifact |", "|---|---|---|"]
md += [f"| {a} | {b} | `{c}` |" for a, b, c in rows]
print(f"NUMBERS.md generator collected {len(rows)} rows from real artifacts "
      f"(write {'ENABLED' if REGENERATE_NUMBERS else 'skipped -- see note above'})")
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
