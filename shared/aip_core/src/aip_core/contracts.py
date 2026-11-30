"""The two series contracts this platform owns.

AIP is the only project in the series that emits anything. It writes these
to disk as plain files; the Asset Economics Engine and the Sensor Integrity
Engine may each optionally read them through their own adapter, never by
importing this module. See docs/CONTRACTS.md and docs/series/SERIES.md.

Both contracts are frozen per Section 6's STRUCTURE rule: additive field
changes are fine, semantic or range changes are breaking and require a
version bump in CONTRACT_VERSION plus a refit of every downstream fitted
parameter.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

import pyarrow as pa
import pyarrow.parquet as pq
from pydantic import BaseModel


class RiskExport(BaseModel):
    """aip_risk_export_v1 -- per-asset failure risk.

    AEE may read this from disk as one optional input among several. It is
    never required: AEE ships its own baseline condition estimator and runs
    standalone with zero AIP present.
    """

    CONTRACT_VERSION: str = "aip_risk_export_v1"

    asset_id: str
    horizon: int
    rul_point: float
    rul_rmse: float
    survival_quantiles: dict[str, float] | None = None
    model_name: str
    model_version: str
    data_provenance_label: Literal["synthetic", "public-real", "not-yet-run"]


class DecisionLineage(BaseModel):
    """aip_decision_lineage_v1 -- evidence trail behind one work order.

    sensor_trust is always the literal string "unaudited" -- AIP never
    measures instrument trust itself. The field exists so SIE has something
    concrete to audit AIP's claims against; it is not a quality score AIP
    computes, and it is not meant to be overridden casually.
    """

    CONTRACT_VERSION: str = "aip_decision_lineage_v1"

    work_order_id: str
    signal_channels: list[str]
    features_used: list[str]
    knowledge_chunk_ids: list[str]
    sensor_trust: Literal["unaudited"] = "unaudited"
    model_name: str
    model_version: str


def _emit(model: BaseModel, path: Path) -> None:
    """Write one record as a single-row parquet file plus a sibling
    <path>.schema.json (the pydantic model's own JSON schema)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    record = model.model_dump(mode="json")
    table = pa.table({k: [v] for k, v in record.items()})
    pq.write_table(table, path)

    schema_path = path.with_suffix(path.suffix + ".schema.json")
    schema_path.write_text(json.dumps(model.model_json_schema(), indent=2))


def emit_risk_export(model: RiskExport, path: Path) -> None:
    _emit(model, path)


def emit_decision_lineage(model: DecisionLineage, path: Path) -> None:
    _emit(model, path)


def _read_one_row(path: Path) -> dict:
    table = pq.read_table(Path(path))
    row = table.to_pylist()[0]
    return row


def read_risk_export(path: Path) -> RiskExport:
    return RiskExport.model_validate(_read_one_row(path))


def read_decision_lineage(path: Path) -> DecisionLineage:
    return DecisionLineage.model_validate(_read_one_row(path))
