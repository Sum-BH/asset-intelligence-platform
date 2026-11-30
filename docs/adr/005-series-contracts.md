# ADR-005: Series contracts (`aip_risk_export_v1`, `aip_decision_lineage_v1`)

- **Status:** Accepted
- **Date:** 2026-11-30
- **Deciders:** Sumedh Bhalerao

## Context

AIP is one of three repositories in a series: AIP predicts asset failure,
a second repository prices the maintenance decision under a budget, and a
third audits whether the sensor readings both of the above depend on can
be trusted at all. The series argument requires these three to share
**zero code** — no repository may import another, list another in its
dependency manifest, or reach into another's source tree. At the same
time, AIP's outputs are genuinely useful inputs to the other two, so some
connection has to exist without becoming a coupling.

## Options considered

1. **A shared library package all three import.** Rejected outright — this
   is exactly the code coupling the series argument forbids, and it would
   mean none of the three repositories could be evaluated independently by
   a stranger, which is a hard requirement for each of them.
2. **A network API AIP serves, the others call.** Rejected for this stage
   — it would require AIP to be running and reachable for the other two to
   function at all, contradicting the requirement that each repository
   ships its own baseline and runs standalone with zero other repositories
   present.
3. **Plain files on disk, read through a single adapter, never imported
   (chosen).** AIP writes two versioned file contracts; the other two
   repositories may optionally read them as files, through one adapter
   each, and must work correctly with neither file present.

## Decision

Define two frozen, versioned contracts in
`shared/aip_core/src/aip_core/contracts.py`:

- **`aip_risk_export_v1`** (`RiskExport`) — per-asset failure risk:
  `asset_id`, `horizon`, `rul_point`, `rul_rmse`, an optional
  `survival_quantiles` map, `model_name`, `model_version`, and a
  `data_provenance_label` restricted to `"synthetic" | "public-real" |
  "not-yet-run"` (the Honesty rule's provenance label, not a free-text
  field).
- **`aip_decision_lineage_v1`** (`DecisionLineage`) — the evidence trail
  behind one work order: `work_order_id`, `signal_channels`,
  `features_used`, `knowledge_chunk_ids`, `model_name`, `model_version`,
  and `sensor_trust`.

Both are implemented as pydantic models, each carrying a literal
`CONTRACT_VERSION` field stamped into every emitted record. Each has an
`emit_*`/`read_*` function pair (`emit_risk_export`/`read_risk_export`,
`emit_decision_lineage`/`read_decision_lineage`) that round-trips one
record to a single-row Parquet file plus a sibling `<file>.schema.json`
(the model's own `model_json_schema()`) — a durable, inspectable,
non-Python-specific interchange format, consistent with "read as a file,
never as an import."

`sensor_trust` on `DecisionLineage` is typed `Literal["unaudited"]` with
that literal as its only allowed value, rather than a float or an
AIP-computed trust score. AIP has no way to audit its own sensors'
integrity — that is the entire reason the third repository in the series
exists. Having AIP report a confidence score on its own instruments would
quietly claim a capability AIP doesn't have, which is exactly the kind of
overreach the series argument exists to catch. The literal type makes that
limitation explicit in the schema itself and makes it a type error, not
just a convention violation, to change the value to anything else by
accident in a later edit.

Full field-level documentation and mutation rules (additive-safe vs.
frozen) live in `docs/CONTRACTS.md`; the series argument itself — why
these three repositories exist together and what "zero code coupling"
actually means in practice — lives in `docs/series/SERIES.md`. This ADR
records why these two specific contracts exist and why `sensor_trust` is
shaped the way it is; it does not restate their full schema.

## Consequences

+ Either downstream repository can be evaluated, run, and explained with
  zero other repositories present — neither file is required to exist.
+ The contracts are inspectable without Python (Parquet + a plain JSON
  schema file), which matters for a reader who only wants to confirm what
  AIP claims to have emitted, not run AIP's code.
+ `sensor_trust`'s fixed literal means AIP's evidence chain can never
  silently drift into self-reporting sensor confidence — a downstream
  change that tried to do so would fail type validation, not just review.
- Both contracts are frozen per the project's STRUCTURE rule: additive
  fields are fine, but any semantic or range change is breaking and
  requires a `CONTRACT_VERSION` bump plus a refit of every downstream
  fitted parameter that consumed the old shape.
- AIP must remember to actually call `emit_risk_export`/
  `emit_decision_lineage` at the right points in its own pipeline for
  these contracts to be more than scaffolding — that wiring is tracked as
  separate, later work, not part of this decision.
