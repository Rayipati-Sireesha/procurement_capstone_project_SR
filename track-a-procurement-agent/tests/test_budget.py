"""Smoke test for budget check using real mock data files."""

from __future__ import annotations

import pytest

from tools.budget import check_budget


def test_check_budget_within_and_over_budget_for_cc003() -> None:
    """CC-003 has $6,900 remaining; validate both within and over-budget outcomes."""
    within_result = check_budget("CC-003", 6_900.0)
    assert within_result["within_budget"] is True
    assert within_result["remaining_budget"] == pytest.approx(6_900.0, abs=0.01)
    assert within_result["overage"] == 0.0

    over_result = check_budget("CC-003", 11_200.0)
    assert over_result["within_budget"] is False
    assert over_result["remaining_budget"] == pytest.approx(6_900.0, abs=0.01)
    assert over_result["overage"] == pytest.approx(4_300.0, abs=0.01)