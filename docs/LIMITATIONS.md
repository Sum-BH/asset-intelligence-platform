# docs/LIMITATIONS.md

Seeded now, grows every phase. Refusal over hallucination — a limitation
recorded honestly is a project asset, not an embarrassment.

## C-MAPSS RUL capping

Reported RMSE on C-MAPSS is not comparable across papers or even across
runs of this repo unless the RUL cap is stated. Most published work clips
the target RUL at a fixed ceiling (commonly 125 or 130 cycles); the
reported number moves materially with the choice. **Whatever cap is used
must be stated explicitly next to every RUL figure in `NUMBERS.md`** — a
bare RMSE number without its cap is not a usable measurement. First real
measurement (2026-11-30, FD001, cap=125): gradient_boosting RMSE=17.59
cycles — see `NUMBERS.md` and `plan.md` §9. This is one subset, one run,
one cap choice; not yet a cross-subset or cross-cap comparison.

## IMS bearing small-n

The IMS dataset provides exactly 3 run-to-failure tests. This is adequate
to build and demonstrate a bearing health index (FFT/envelope features +
anomaly scoring + tracking), but it is not enough data to support any
statistical claim about generalization across bearing populations. Any
health-index result from this dataset should be framed as a demonstration,
not a validated detector.

## ai4i2020 removed, not replaced

The `ai4i2020` dataset was dropped from the registry (see `plan.md` §5,
`docs/DATA.md`) over disputed licensing. No equivalent small tabular PdM
dataset currently fills the gap it was informally used for (KPI dashboard
seeding). This is an acceptable gap, not something to backfill with an
unverified substitute.

## RAG corpus still in draft

All 18 knowledge-base documents in `data/corpus/` carry a
`review_status: DRAFT` header. The content is assistant-drafted technical
writing (industry-standard condition-monitoring knowledge), not yet
rewritten in the repo author's own voice or verified against their own
field experience — the author's review of this content is deliberately
deferred, not removed; see `plan.md` §6 for the exact standing instruction
and its trigger points. Until that review happens, any faithfulness/
grounding metric measured against this corpus demonstrates that the
retrieval pipeline works, not that the underlying guidance is
publication-quality — no such metric may enter a paper claim or public
write-up before then.

## Environment-specific test path (this machine) — resolved, not a gap

`duckdb` and `ortools` cannot be imported under native Windows Python on
the primary desktop machine — Smart App Control blocks their compiled
native extensions from loading (confirmed via the CodeIntegrity event log,
not a code defect). Rather than disable that security feature, the fix is
to run those tests inside WSL2, where the policy doesn't apply — see
`CLAUDE.md`'s "Resolving the duckdb/ortools block" section for the exact
setup. Full suite there: 60 passed, 0 failed, 0 errors (2026-11-30). This
is a per-machine quirk, not a platform limitation, and not unverified
anymore — just run via WSL2 on this machine, natively on others if Smart
App Control isn't enforcing there.
