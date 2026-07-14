"""Tests for required policy compliance scenarios."""

from __future__ import annotations

from models import PurchaseRequest
from tools.policy_compliance import check_policy_compliance


def test_pol004_catering_prohibition_deny() -> None:
    """REQ-009-style catering request should produce POL-004 with forced deny."""
    request = PurchaseRequest(
        request_id="REQ-009-SMOKE",
        requestor="P. Harrington",
        cost_center_id="CC-005",
        vendor_name="Summit Catering Co.",
        vendor_id="V-017",
        category="catering",
        item_description="Leadership offsite catering",
        quantity=1,
        unit_price=3_200.00,
        total_amount=3_200.00,
    )

    result = check_policy_compliance(request)
    pol004 = [item for item in result["violations"] if item["policy_id"] == "POL-004"]
    assert len(pol004) == 1
    assert pol004[0]["forced_decision"] == "deny"


def test_pol002_manager_approval_threshold_escalate() -> None:
    """Requests in the $10,000-$49,999 range should include POL-002 escalation."""
    request = PurchaseRequest(
        request_id="REQ-POL002",
        requestor="M. Okonkwo",
        cost_center_id="CC-001",
        vendor_name="BlueSky Cloud Solutions",
        vendor_id="V-002",
        category="software_licenses",
        item_description="Software license renewal",
        quantity=1,
        unit_price=20_000.00,
        total_amount=20_000.00,
    )

    result = check_policy_compliance(request)
    pol002 = [item for item in result["violations"] if item["policy_id"] == "POL-002"]
    assert len(pol002) == 1
    assert pol002[0]["forced_decision"] == "escalate"


def test_pol005_expired_contract_vendor_deny() -> None:
    """REQ-007 should include POL-005 denial for expired-contract vendor V-010."""
    request = PurchaseRequest(
        request_id="REQ-007",
        requestor="C. Johnson",
        cost_center_id="CC-010",
        vendor_name="Crestview Print and Media",
        vendor_id="V-010",
        category="marketing_materials",
        item_description="Q1 campaign print collateral",
        quantity=1,
        unit_price=5_400.00,
        total_amount=5_400.00,
    )

    result = check_policy_compliance(request)
    pol005 = [item for item in result["violations"] if item["policy_id"] == "POL-005"]
    assert len(pol005) == 1
    assert pol005[0]["forced_decision"] == "deny"