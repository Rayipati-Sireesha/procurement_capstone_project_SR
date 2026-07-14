## Why

The project needs a production-ready procurement intelligence agent that applies budget, policy, vendor, and risk checks consistently for every purchase request. This change defines the required behavior so implementation and testing can proceed with clear acceptance criteria.

## What Changes

- Define a structured purchase-request intake capability with required fields and validation rules.
- Define a unified check suite covering budget, policy compliance, vendor duplication, and risk assessment.
- Define deterministic recommendation decisioning that maps check outcomes to approve, deny, or escalate.
- Define explicit handling for ambiguous and near-threshold scenarios visible in sample data.

## Capabilities

### New Capabilities
- `procurement-request-intake`: Validate and normalize incoming purchase requests before evaluation.
- `procurement-check-suite`: Execute the four mandatory procurement checks and return structured results.
- `procurement-decisioning`: Map check outcomes to a single recommendation and rationale.
- `procurement-edge-case-handling`: Apply consistent behavior for ambiguous and near-threshold requests.

### Modified Capabilities
- None.

## Impact

- Affects `models.py`, `agent.py`, `tools/*.py`, and test coverage under `tests/` and `solutions/tests/`.
- Introduces stricter behavioral contracts for recommendations and rationale quality.
- Requires scenario-based tests tied to the new OpenSpec requirements.

## Risks

- Decision-order ambiguity can cause inconsistent outcomes across edge cases.
- Policy interpretation drift (especially POL-002 and near-threshold handling) can reduce test determinism.
- Incomplete tool error contracts can create silent failures if not standardized.
