# src/demand_platform/config.py
# Central place for config constants / env var reads (placeholder)

import os

def get_env(name: str, default: str = "") -> str:
    return os.getenv(name, default)
