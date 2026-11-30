"""aip_core: shared configuration, logging and dataset registry."""

from aip_core.config import DATASETS, Paths, Settings, paths, settings  # noqa: F401
from aip_core.contracts import (  # noqa: F401
    DecisionLineage,
    RiskExport,
    emit_decision_lineage,
    emit_risk_export,
    read_decision_lineage,
    read_risk_export,
)

__version__ = "1.1.0"
