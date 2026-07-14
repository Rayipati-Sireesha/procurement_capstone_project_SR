"""Smoke test for vendor duplication behavior under POL-001."""

from __future__ import annotations

from tools.vendor_duplication import check_vendor_duplication


def test_req008_novaprint_conflicts_with_active_office_supply_vendors() -> None:
    """REQ-008 should conflict with V-001 and V-003 above the POL-001 threshold."""
    result = check_vendor_duplication(
        vendor_id="V-012",
        category="office_supplies",
        requested_amount=28_500.00,
    )

    assert result["threshold_triggered"] is True
    assert result["violation"] is True
    assert set(result["conflicting_vendor_ids"]) == {"V-001", "V-003"}