"""Round-trip and invariant tests for the two series contracts."""

from __future__ import annotations

from aip_core.contracts import (
    DecisionLineage,
    RiskExport,
    emit_decision_lineage,
    emit_risk_export,
    read_decision_lineage,
    read_risk_export,
)


def test_risk_export_round_trip(tmp_path):
    original = RiskExport(
        asset_id="unit-001",
        horizon=30,
        rul_point=41.0,
        rul_rmse=12.5,
        survival_quantiles={"p10": 20.0, "p50": 41.0, "p90": 70.0},
        model_name="rf-baseline",
        model_version="0.1.0",
        data_provenance_label="synthetic",
    )
    path = tmp_path / "risk_export.parquet"
    emit_risk_export(original, path)

    assert path.exists()
    assert path.with_suffix(".parquet.schema.json").exists()

    loaded = read_risk_export(path)
    assert loaded == original


def test_decision_lineage_round_trip(tmp_path):
    original = DecisionLineage(
        work_order_id="wo-001",
        signal_channels=["vibration_rms", "temperature"],
        features_used=["rolling_mean_10", "rolling_std_10"],
        knowledge_chunk_ids=["heur-vib-0001#2"],
        model_name="report-composer",
        model_version="0.1.0",
    )
    path = tmp_path / "decision_lineage.parquet"
    emit_decision_lineage(original, path)

    loaded = read_decision_lineage(path)
    assert loaded == original


def test_sensor_trust_always_unaudited():
    lineage = DecisionLineage(
        work_order_id="wo-002",
        signal_channels=[],
        features_used=[],
        knowledge_chunk_ids=[],
        model_name="report-composer",
        model_version="0.1.0",
    )
    assert lineage.sensor_trust == "unaudited"


def test_contract_version_stamps():
    assert RiskExport(
        asset_id="a",
        horizon=1,
        rul_point=1.0,
        rul_rmse=1.0,
        model_name="m",
        model_version="v",
        data_provenance_label="not-yet-run",
    ).CONTRACT_VERSION == "aip_risk_export_v1"
    assert DecisionLineage(
        work_order_id="wo",
        signal_channels=[],
        features_used=[],
        knowledge_chunk_ids=[],
        model_name="m",
        model_version="v",
    ).CONTRACT_VERSION == "aip_decision_lineage_v1"
