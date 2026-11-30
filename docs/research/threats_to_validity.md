# Threats to validity

Seeded from what's already known; grows as real experiments run.

- **Synthetic-data fallback.** Several notebooks (NB01–04) transparently
  fall back to synthetic C-MAPSS-format data when `data/raw/cmapss/` is
  absent. Any figure from a run that used the fallback must be labeled
  `synthetic`, never conflated with a `public-real` result.
- **IMS small-n** (see `docs/LIMITATIONS.md`) — 3 run-to-failure tests is
  not enough to support a generalization claim.
- **RUL cap sensitivity** (see `docs/LIMITATIONS.md`) — RMSE is not
  comparable without stating the cap.
- **Corpus draft status** (see `plan.md` §6) — any RAG-quality claim is
  bounded by the corpus's current draft state.
- **Environment-specific test gap** (see `plan.md` §7) — part of the test
  suite is currently unverifiable on the primary development machine for
  reasons unrelated to the code.
- The series argument (this repo is one of three) is explicitly **not** a
  threat to validity for AIP's own claims — AIP must stand on its own
  evidence regardless of the other two repos' existence.
