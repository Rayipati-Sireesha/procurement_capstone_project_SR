"""Pydantic v2 models for procurement intake and recommendation output."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class PurchaseRequest(BaseModel):
    """Structured purchase request accepted for procurement evaluation."""

    request_id: str
    requestor: str
    cost_center_id: str
    vendor_name: str
    vendor_id: str
    category: str
    item_description: str
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)
    total_amount: float = Field(gt=0)
    expected_outcome: str | None = None
    outcome_reason: str | None = None

    @model_validator(mode="after")
    def validate_total_amount_consistency(self) -> "PurchaseRequest":
        """Ensure total_amount aligns with quantity * unit_price within currency tolerance."""
        expected_total = self.quantity * self.unit_price
        if abs(self.total_amount - expected_total) > 0.01:
            raise ValueError(
                "total_amount must match quantity * unit_price within a 0.01 tolerance"
            )
        return self


class ProcurementRecommendation(BaseModel):
    """Structured recommendation output produced by the procurement agent."""

    request_id: str
    decision: Literal["approve", "deny", "escalate"]
    rationale: str

    @field_validator("rationale")
    @classmethod
    def rationale_non_empty(cls, value: str) -> str:
        """Reject empty or whitespace-only rationale values."""
        if not value.strip():
            raise ValueError("rationale must be a non-empty string")
        return value