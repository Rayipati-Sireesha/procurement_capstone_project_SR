"""Tests for the mock data loader contract."""

from __future__ import annotations

from data.loader import load_budgets, load_policies, load_requests, load_vendors


def test_load_budgets_returns_records() -> None:
    budgets = load_budgets()
    assert isinstance(budgets, list)
    assert len(budgets) > 0
    assert "cost_center_id" in budgets[0]


def test_load_vendors_returns_records() -> None:
    vendors = load_vendors()
    assert isinstance(vendors, list)
    assert len(vendors) > 0
    assert "vendor_id" in vendors[0]


def test_load_policies_returns_records() -> None:
    policies = load_policies()
    assert isinstance(policies, list)
    assert len(policies) > 0
    assert "policy_id" in policies[0]


def test_load_requests_returns_records() -> None:
    requests = load_requests()
    assert isinstance(requests, list)
    assert len(requests) > 0
    assert "request_id" in requests[0]