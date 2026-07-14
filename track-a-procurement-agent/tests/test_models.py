"""Tests for procurement data models."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from models import ProcurementRecommendation, PurchaseRequest


def _valid_request_payload() -> dict[str, object]:
    return {
        "request_id": "REQ-001",
        "requestor": "M. Okonkwo",
        "cost_center_id": "CC-001",
        "vendor_name": "BlueSky Cloud Solutions",
        "vendor_id": "V-002",
        "category": "software_licenses",
        "item_description": "Annual license renewal",
        "quantity": 500,
        "unit_price": 48.0,
        "total_amount": 24000.0,
    }


def test_purchase_request_accepts_fixture_metadata_fields() -> None:
    payload = _valid_request_payload() | {
        "expected_outcome": "approve",
        "outcome_reason": "Fixture-only label",
    }
    request = PurchaseRequest(**payload)
    assert request.expected_outcome == "approve"
    assert request.outcome_reason == "Fixture-only label"


def test_purchase_request_rejects_inconsistent_total_amount() -> None:
    payload = _valid_request_payload() | {"total_amount": 23999.0}
    with pytest.raises(ValidationError):
        PurchaseRequest(**payload)


def test_recommendation_decision_and_rationale_contract() -> None:
    recommendation = ProcurementRecommendation(
        request_id="REQ-001",
        decision="approve",
        rationale="Budget and policy checks passed.",
    )
    assert recommendation.decision == "approve"

    with pytest.raises(ValidationError):
        ProcurementRecommendation(
            request_id="REQ-001",
            decision="approve",
            rationale="   ",
        )