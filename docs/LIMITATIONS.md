# docs/LIMITATIONS.md

Seeded now, grows every phase. Refusal over hallucination — a limitation
recorded honestly is a project asset, not an embarrassment.

## C-MAPSS RUL capping

Reported RMSE on C-MAPSS is not comparable across papers or even across
runs of this repo unless the RUL cap is stated. Most published work clips
the target RUL at a fixed ceiling (commonly 125 or 130 cycles); the
reported number moves materially with the choice. **Whatever cap is used
must be stated explicitly next to every RUL figure in `NUMBERS.md`** — a
bare RMSE number without its cap is not a usable measurement.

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

Several of the 12 knowledge-base documents in `data/corpus/` carry a
`review_status: DRAFT — rewrite before publishing` header. Until that
rewrite happens (owned by the repo author, not an agent task — see
`plan.md` §6), any faithfulness/grounding metric measured against this
corpus demonstrates that the retrieval pipeline works, not that the
underlying guidance is publication-quality.

## Environment-specific test gap (this machine)

As of 2026-11-30, `duckdb` and `ortools` cannot be imported on the primary
desktop development machine — a Windows Application Control policy blocks
their compiled native extensions from loading. This blocks real test
execution for `m1_data_engineering`, `m5_agentic_orchestration`, and
`m6_mlops_deployment` (which depends on `m5`) on this specific machine.
Confirmed to be an OS policy, not a code defect — every other compiled
dependency in the stack imports fine. See `plan.md` §7 and `CLAUDE.md`'s
"Known environment blocker" section. This is a per-machine limitation, not
a platform limitation — it may not reproduce on the ASUS laptop or after
the policy is adjusted.
