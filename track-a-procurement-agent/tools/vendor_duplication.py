"""Vendor duplication check tool for POL-001 single-source restrictions."""

from __future__ import annotations

from data.loader import load_vendors

POL001_THRESHOLD = 25_000.00


def check_vendor_duplication(
    vendor_id: str,
    category: str,
    requested_amount: float,
) -> dict[str, object]:
    """Check for active contracted-vendor conflicts under POL-001.

    This tool identifies other vendors with active contracts in the same category.
    POL-001 only triggers when the request amount is greater than $25,000 in a
    category where active contracted alternatives exist.

    Args:
        vendor_id: Vendor identifier from the purchase request.
        category: Purchase category from the purchase request.
        requested_amount: Total request amount in USD.

    Returns:
        A structured result containing:
        - vendor_id (str): Requested vendor ID.
        - category (str): Category checked.
        - requested_amount (float): Amount checked against POL-001 threshold.
        - threshold (float): POL-001 trigger threshold.
        - threshold_triggered (bool): True when requested_amount > threshold.
        - violation (bool): True when threshold is triggered and conflicts exist.
        - conflicting_vendor_ids (list[str]): Active contracted vendor IDs in the category.
        - conflicting_vendor_names (list[str]): Matching names for conflicting vendors.
        - error (str, optional): Present when vendor data cannot be loaded.
    """
    try:
        vendors = load_vendors()
    except Exception as exc:  # pragma: no cover
        return {
            "vendor_id": vendor_id,
            "category": category,
            "requested_amount": requested_amount,
            "threshold": POL001_THRESHOLD,
            "threshold_triggered": requested_amount > POL001_THRESHOLD,
            "violation": False,
            "conflicting_vendor_ids": [],
            "conflicting_vendor_names": [],
            "error": f"Vendor data could not be loaded: {exc}",
        }

    conflicts = [
        row
        for row in vendors
        if row.get("vendor_id") != vendor_id
        and row.get("category") == category
        and row.get("contract_status") == "active"
    ]

    conflict_ids = [str(row.get("vendor_id", "")) for row in conflicts]
    conflict_names = [str(row.get("name", "")) for row in conflicts]
    threshold_triggered = requested_amount > POL001_THRESHOLD

    return {
        "vendor_id": vendor_id,
        "category": category,
        "requested_amount": requested_amount,
        "threshold": POL001_THRESHOLD,
        "threshold_triggered": threshold_triggered,
        "violation": threshold_triggered and len(conflict_ids) > 0,
        "conflicting_vendor_ids": conflict_ids,
        "conflicting_vendor_names": conflict_names,
    }