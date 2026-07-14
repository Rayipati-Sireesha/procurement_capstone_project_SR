"""Single point of access for all mock_data JSON fixtures."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_MOCK_DATA_DIR = Path(__file__).resolve().parent.parent / "mock_data"


def _load_json_list(filename: str) -> list[dict[str, Any]]:
    """Load and parse a mock data JSON list by filename."""
    path = _MOCK_DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Mock data file not found: {path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"Expected JSON array in {path}")
    return payload


def load_budgets() -> list[dict[str, Any]]:
    """Return budget records from mock_data/budgets.json."""
    return _load_json_list("budgets.json")


def load_vendors() -> list[dict[str, Any]]:
    """Return vendor records from mock_data/vendors.json."""
    return _load_json_list("vendors.json")


def load_policies() -> list[dict[str, Any]]:
    """Return policy records from mock_data/policies.json."""
    return _load_json_list("policies.json")


def load_requests() -> list[dict[str, Any]]:
    """Return purchase request records from mock_data/requests.json."""
    return _load_json_list("requests.json")