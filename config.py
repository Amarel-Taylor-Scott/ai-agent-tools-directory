"""
Configuration loader — .env + config.yaml + env-var overrides.
"""

import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()

_ROOT = Path(__file__).resolve().parent

DEFAULTS = {
    "scan": {
        "concurrency": 5,
        "timeout": 30,
    },
    "report": {
        "output": "README.md",
    },
}


def _deep_merge(base: dict, override: dict) -> dict:
    merged = base.copy()
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k] = _deep_merge(merged[k], v)
        else:
            merged[k] = v
    return merged


def load_config() -> dict:
    cfg = DEFAULTS.copy()
    yaml_path = _ROOT / "config.yaml"
    if yaml_path.exists():
        with open(yaml_path) as f:
            file_cfg = yaml.safe_load(f) or {}
        cfg = _deep_merge(cfg, file_cfg)

    # Env-var overrides
    env_map = {
        "SCAN_CONCURRENCY": ("scan", "concurrency", int),
        "SCAN_TIMEOUT": ("scan", "timeout", float),
    }
    for env_var, (section, key, cast) in env_map.items():
        val = os.environ.get(env_var)
        if val is not None:
            cfg.setdefault(section, {})[key] = cast(val)
    return cfg


CONFIG = load_config()
