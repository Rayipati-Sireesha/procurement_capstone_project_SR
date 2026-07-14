## 1. Models

- [ ] 1.1 Implement PurchaseRequest with full sample-field coverage, including optional fixture metadata fields.
- [ ] 1.2 Add Pydantic validators for quantity, unit_price, total_amount, and amount consistency checks.
- [ ] 1.3 Implement ProcurementRecommendation constrained to `approve`, `deny`, `escalate` with non-empty rationale.

## 2. Data Loader

- [ ] 2.1 Ensure all tool code reads fixture data through `data/loader.py` only.
- [ ] 2.2 Add loader error propagation tests for missing or unreadable data files.

## 3. Budget Tool (`check_budget`)

- [ ] 3.1 Implement check_budget input contract (`cost_center_id`, `requested_amount`).
- [ ] 3.2 Return structured budget output (`within_budget`, `remaining_budget`, `overage`, context fields).
- [ ] 3.3 Implement explicit unknown-cost-center and data-unavailable error responses.

## 4. Vendor Duplication Tool (`check_vendor_duplication`)

- [ ] 4.1 Implement vendor/category conflict lookup against active contracted vendors.
- [ ] 4.2 Implement POL-001 threshold-aware conflict signaling for caller decisioning.
- [ ] 4.3 Implement explicit unknown-vendor and data-unavailable error responses.

## 5. Policy Compliance Tool (`check_policy_compliance`)

- [ ] 5.1 Implement evaluation across POL-001 through POL-008 for each request.
- [ ] 5.2 Return structured violations with `policy_id`, violated rule text, and forced decision.
- [ ] 5.3 Implement explicit policy-data and vendor-data load error responses.

## 6. Risk Assessment Tool (`assess_risk`)

- [ ] 6.1 Implement risk profile return shape (`compliance_flag`, `contract_status`, `risk_level`).
- [ ] 6.2 Implement deterministic risk mapping across `low`, `medium`, `high`, `critical`.
- [ ] 6.3 Implement explicit unknown-vendor error response behavior.

## 7. Agent Wiring and Decisioning

- [ ] 7.1 Wire agent to execute all four tools for every valid request.
- [ ] 7.2 Implement deterministic precedence (`escalate` > `deny` > `approve`).
- [ ] 7.3 Ensure tool failures are surfaced and force escalation-capable fallback behavior.
- [ ] 7.4 Ensure final output always contains allowed decision and non-empty rationale.

## 8. Tests and Evidence

- [ ] 8.1 Add unit tests covering primary success path for each tool.
- [ ] 8.2 Add unit tests for each tool error behavior contract.
- [ ] 8.3 Add scenario-driven agent tests for approve, deny, escalate, and ambiguous edge cases.
- [ ] 8.4 Run `openspec validate add-procurement-intelligence-agent`.
- [ ] 8.5 Run `pytest tests/ -v --tb=short --junitxml=docs/test-results.xml`.
