# Frozen contracts

This platform owns two contracts, both defined in `shared/aip_core/src/aip_core/contracts.py`.
Both are **additive-only**: a new optional field is fine, a semantic or range
change is breaking and requires a version bump in `CONTRACT_VERSION` plus a
refit of every downstream fitted parameter (see CLAUDE.md's STRUCTURE rule).

AIP is the only project in the series that emits anything. The Asset
Economics Engine and the Sensor Integrity Engine each read these as plain
files on disk through their own adapter, never by importing this module.
Neither requires either file to exist -- both ship their own baseline and
run standalone. See `docs/series/SERIES.md` for the full argument.

Both contracts are delivered as a single-row Parquet file plus a sibling
`<file>.schema.json` (the pydantic model's own `model_json_schema()`),
written by `emit_risk_export()` / `emit_decision_lineage()` and read back by
`read_risk_export()` / `read_decision_lineage()`.

## `aip_risk_export_v1` -- `RiskExport`

Per-asset failure risk. AEE may read this as one optional input among
several for its own condition estimate; it is never required.

| Field | Type | Mutation rule |
|---|---|---|
| `asset_id` | `str` | frozen |
| `horizon` | `int` | additive-safe |
| `rul_point` | `float` | frozen (unit: cycles/time-steps, matches the producing model) |
| `rul_rmse` | `float` | frozen |
| `survival_quantiles` | `dict[str, float] \| None` | additive-safe -- optional, only present if the producing model can derive a survival curve |
| `model_name` | `str` | frozen |
| `model_version` | `str` | frozen |
| `data_provenance_label` | `"synthetic" \| "public-real" \| "not-yet-run"` | frozen -- the Honesty rule's provenance label, not a free-text field |

## `aip_decision_lineage_v1` -- `DecisionLineage`

The evidence trail behind one work order. SIE may read this to trace which
decisions consumed a channel it later flags as untrustworthy.

| Field | Type | Mutation rule |
|---|---|---|
| `work_order_id` | `str` | frozen |
| `signal_channels` | `list[str]` | additive-safe (list contents, not the field's existence) |
| `features_used` | `list[str]` | additive-safe |
| `knowledge_chunk_ids` | `list[str]` | additive-safe |
| `sensor_trust` | `Literal["unaudited"]`, default `"unaudited"` | **frozen, and not a measurement.** AIP never computes an instrument-trust score -- it always stamps this literal string. The field exists so SIE has something concrete to audit AIP's own claim against, not so AIP can self-report sensor health. Changing this to anything other than the fixed literal is a contract violation, not a feature. |
| `model_name` | `str` | frozen |
| `model_version` | `str` | frozen |

## Why `sensor_trust` is a literal, not a score

AIP's thesis is that it predicts failure; it takes the instrument readings
it's given on faith. Pretending otherwise -- e.g. having AIP compute its own
confidence in its sensors -- would quietly undermine the reason SIE exists.
`sensor_trust` is typed as `Literal["unaudited"]` specifically so this can't
drift into a real field by accident in a later edit.
