# Reproducing this repo's results

Every measured result in this repo is listed in `NUMBERS.md` (15 rows as of
2026-12-13), each with the command, commit hash and device that produced it.
Reproduce them with:

```bash
git clone <this repo>
cd asset-intelligence-platform
make setup                      # shared venv, all 6 members, dev tooling
make data                       # public datasets into data/raw/
make nb-exec PHASE=phase1       # repeat for phase2, phase4, phase5
```

Every figure in `NUMBERS.md` carries the exact command, commit hash, and
device that produced it — use those, not a guess, to reproduce a specific
number. If `uv run pytest` fails with `DLL load failed ... Application
Control policy has blocked this file`, that's a known Windows-specific
environment issue (see `CLAUDE.md`), not a reproducibility problem with the
code itself.
