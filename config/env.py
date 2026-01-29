from __future__ import annotations

import json
import os
from pathlib import Path

_ENV_LOADED = False


def _load_env_file() -> None:
    global _ENV_LOADED
    if _ENV_LOADED:
        return
    _ENV_LOADED = True

    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            continue
        if (value.startswith("'") and value.endswith("'")) or (
            value.startswith('"') and value.endswith('"')
        ):
            value = value[1:-1]
        if key not in os.environ:
            os.environ[key] = value


def get_env(name: str, default: str | None = None, required: bool = False) -> str | None:
    _load_env_file()
    value = os.getenv(name)
    if value is None or value == "":
        if required:
            raise RuntimeError(f"Missing required env var: {name}")
        return default
    return value


def get_env_int(name: str, default: int | None = None, required: bool = False) -> int | None:
    value = get_env(name, default=None, required=required)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError as exc:
        raise RuntimeError(f"Invalid int for env var {name}: {value}") from exc


def get_env_json(name: str, default=None, required: bool = False):
    value = get_env(name, default=None, required=required)
    if value is None:
        return default
    try:
        return json.loads(value)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Invalid JSON for env var {name}: {exc}") from exc
