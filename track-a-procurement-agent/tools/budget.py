"""Budget check tool for verifying cost center spending limits."""

from __future__ import annotations

from data.loader import load_budgets


def check_budget(cost_center_id: str, requested_amount: float) -> dict[str, object]:
    """Evaluate a purchase amount against the remaining budget for a cost center.

    Args:
        cost_center_id: Cost center identifier from the purchase request.
        requested_amount: Requested purchase amount in USD.

    Returns:
        A structured result dict with keys:
        - cost_center_id (str): The cost center that was checked.
        - requested_amount (float): The input requested amount.
        - remaining_budget (float): Remaining budget for the cost center.
        - within_budget (bool): True when requested_amount <= remaining_budget.
        - overage (float): The amount above remaining budget, or 0.0 when within budget.
        - error (str, optional): Present when budget data cannot be loaded or when
          the cost center does not exist.
    """
    try:
        budgets = load_budgets()
    except Exception as exc:  # pragma: no cover - exact exception depends on loader failure mode.
        return {
            "cost_center_id": cost_center_id,
            "requested_amount": requested_amount,
            "remaining_budget": 0.0,
            "within_budget": False,
            "overage": requested_amount,
            "error": f"Budget data could not be loaded: {exc}",
        }

    center = next((row for row in budgets if row.get("cost_center_id") == cost_center_id), None)
    if center is None:
        return {
            "cost_center_id": cost_center_id,
            "requested_amount": requested_amount,
            "remaining_budget": 0.0,
            "within_budget": False,
            "overage": requested_amount,
            "error": f"Cost center '{cost_center_id}' not found in budget data.",
        }

    remaining_raw = center.get("remaining_budget", center.get("remaining", 0.0))
    remaining_budget = float(remaining_raw)
    overage = max(0.0, requested_amount - remaining_budget)

    return {
        "cost_center_id": cost_center_id,
        "requested_amount": requested_amount,
        "remaining_budget": remaining_budget,
        "within_budget": overage == 0.0,
        "overage": round(overage, 2),
    }