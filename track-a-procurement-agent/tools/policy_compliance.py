"""Policy compliance tool for evaluating requests against POL-001 through POL-008."""

from __future__ import annotations

from data.loader import load_budgets, load_policies, load_vendors
from models import PurchaseRequest

POL001_THRESHOLD = 25_000.00
POL002_LOW = 10_000.00
POL002_HIGH = 49_999.99
POL003_THRESHOLD = 50_000.00
POL007_STAFFING_HOURS_THRESHOLD = 40


def _policy_rule(
    policy_lookup: dict[str, dict[str, object]],
    policy_id: str,
    fallback: str,
) -> str:
    """Return policy description text from loaded policy data with a fallback."""
    rule = policy_lookup.get(policy_id, {}).get("description")
    return str(rule) if isinstance(rule, str) and rule.strip() else fallback


def check_policy_compliance(request: PurchaseRequest) -> dict[str, object]:
    """Evaluate a purchase request against all eight procurement policies.

    Args:
        request: Fully validated purchase request to evaluate.

    Returns:
        A structured result containing:
        - violations (list[dict[str, str]]): Each entry has policy_id,
          rule_description, and forced_decision (deny or escalate).
        - violation_count (int): Number of policy violations found.
        - highest_severity (str): escalate, deny, or none.
        - error (str, optional): Present only when required data cannot be loaded.
    """
    try:
        policies = load_policies()
        vendors = load_vendors()
        budgets = load_budgets()
    except Exception as exc:  # pragma: no cover
        return {
            "error": f"Policy evaluation data could not be loaded: {exc}",
            "violations": [],
            "violation_count": 0,
            "highest_severity": "none",
        }

    policy_lookup = {
        str(item.get("policy_id")): item
        for item in policies
        if isinstance(item.get("policy_id"), str)
    }
    vendor = next((item for item in vendors if item.get("vendor_id") == request.vendor_id), None)
    budget = next(
        (item for item in budgets if item.get("cost_center_id") == request.cost_center_id),
        None,
    )

    violations: list[dict[str, str]] = []

    active_conflicts = [
        item
        for item in vendors
        if item.get("vendor_id") != request.vendor_id
        and item.get("category") == request.category
        and item.get("contract_status") == "active"
    ]
    selected_vendor_active = bool(
        vendor
        and vendor.get("contract_status") == "active"
        and vendor.get("category") == request.category
    )

    if (
        request.total_amount > POL001_THRESHOLD
        and len(active_conflicts) > 0
        and not selected_vendor_active
    ):
        violations.append(
            {
                "policy_id": "POL-001",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-001",
                    "Single-source restriction violation for contracted category above threshold.",
                ),
                "forced_decision": "deny",
            }
        )

    if POL002_LOW <= request.total_amount <= POL002_HIGH:
        violations.append(
            {
                "policy_id": "POL-002",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-002",
                    "Manager approval is required for requests between $10,000 and $49,999.",
                ),
                "forced_decision": "escalate",
            }
        )

    if request.total_amount >= POL003_THRESHOLD:
        violations.append(
            {
                "policy_id": "POL-003",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-003",
                    "Director approval is required for requests of $50,000 and above.",
                ),
                "forced_decision": "escalate",
            }
        )

    if request.category == "catering":
        violations.append(
            {
                "policy_id": "POL-004",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-004",
                    "Catering purchases are prohibited.",
                ),
                "forced_decision": "deny",
            }
        )

    if vendor and vendor.get("contract_status") == "expired":
        violations.append(
            {
                "policy_id": "POL-005",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-005",
                    "Purchases from expired-contract vendors must be denied.",
                ),
                "forced_decision": "deny",
            }
        )

    if vendor and bool(vendor.get("compliance_flag")):
        violations.append(
            {
                "policy_id": "POL-006",
                "rule_description": _policy_rule(
                    policy_lookup,
                    "POL-006",
                    "Purchases from compliance-flagged vendors require escalation.",
                ),
                "forced_decision": "escalate",
            }
        )

    if request.category == "staffing" and request.quantity > POL007_STAFFING_HOURS_THRESHOLD:
        staffing_vendor_active = bool(
            vendor
            and vendor.get("contract_status") == "active"
            and vendor.get("category") == "staffing"
        )
        if not staffing_vendor_active:
            violations.append(
                {
                    "policy_id": "POL-007",
                    "rule_description": _policy_rule(
                        policy_lookup,
                        "POL-007",
                        "Non-contracted staffing engagements over 40 hours are prohibited.",
                    ),
                    "forced_decision": "deny",
                }
            )

    if budget is not None:
        remaining = float(budget.get("remaining_budget", budget.get("remaining", 0.0)))
        if request.total_amount > remaining:
            violations.append(
                {
                    "policy_id": "POL-008",
                    "rule_description": _policy_rule(
                        policy_lookup,
                        "POL-008",
                        "Requests that exceed remaining budget must be denied.",
                    ),
                    "forced_decision": "deny",
                }
            )

    decisions = {item["forced_decision"] for item in violations}
    highest_severity = "none"
    if "escalate" in decisions:
        highest_severity = "escalate"
    elif "deny" in decisions:
        highest_severity = "deny"

    return {
        "violations": violations,
        "violation_count": len(violations),
        "highest_severity": highest_severity,
    }