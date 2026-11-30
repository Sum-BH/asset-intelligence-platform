# Activates the venv shared with asset-economics-engine and
# sensor-integrity-engine. This venv lives inside this repo.
#
# `uv run` only auto-detects a venv named ".venv" -- without this, it
# silently creates its own separate .venv instead of using the shared one.
$env:UV_PROJECT_ENVIRONMENT = "$PSScriptRoot\aip_aee_sie_venv"
& "$PSScriptRoot\aip_aee_sie_venv\Scripts\Activate.ps1"
