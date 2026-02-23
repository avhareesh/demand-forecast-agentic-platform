# demand-forecast-agentic-platform

Agentic platform for demand forecasting + prioritization + (optional) notifications.

## Repo structure
- docs/ : architecture, data dictionary, runbook
- src/  : Azure Functions app + python package (demand_platform)
- infra/terraform : Azure infra as code (optional)
- notebooks/ : EDA + feature engineering (optional)
- tools/ : helper scripts (optional)

## Quick start (local)
1. Create venv
2. Install requirements
3. Run function app locally (Azure Functions Core Tools)

> Note: Do NOT commit secrets. Use local.settings.json locally and keep only the template in git.
