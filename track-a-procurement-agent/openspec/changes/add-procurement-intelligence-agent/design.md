## Context

The repository contains mock procurement data and tool stubs for budget, policy, vendor, and risk checks. The next step is to define a cohesive design for an agent that produces one structured recommendation (`approve`, `deny`, or `escalate`) with a non-empty rationale and robust error handling.

## Goals / Non-Goals

**Goals:**
- Enforce a stable request contract for procurement evaluation.
- Standardize execution and aggregation of the four checks.
- Produce deterministic recommendation outcomes for comparable inputs.
- Handle ambiguous and near-threshold cases with explicit escalation behavior.

**Non-Goals:**
- Adding new data sources beyond `mock_data/` in this change.
- Building a UI or workflow engine outside the agent and tool boundary.
- Optimizing for model provider portability beyond current project constraints.

## Decisions

- Use a typed intake model as the only accepted request shape.
  - Rationale: prevents inconsistent downstream logic and simplifies testing.
  - Alternative considered: permissive dict input with ad hoc checks. Rejected due to fragile behavior.
- Execute checks as independent tool results, then aggregate into a decision object.
  - Rationale: improves traceability and unit-testability per check.
  - Alternative considered: monolithic decision function. Rejected due to poor debuggability.
- Use rule-first decisioning with explicit precedence: escalation signals first, then hard deny signals, then approval.
  - Rationale: creates deterministic outcomes and clear rationale generation.
  - Alternative considered: weighted scoring. Rejected for lower explainability in this phase.
- Treat tool failures as surfaced errors that influence recommendation rationale.
  - Rationale: aligns with project requirement to never silently ignore tool errors.
  - Alternative considered: swallow errors and continue. Rejected due to safety and auditability risks.
- Apply fixed tool selection for every valid request: check_budget, check_vendor_duplication,
  check_policy_compliance, and assess_risk.
  - Rationale: ensures complete and predictable evidence collection for decisioning.
  - Alternative considered: conditional tool invocation by category/amount. Rejected due to traceability gaps.

## Risks / Trade-offs

- [Risk] Overly strict rules may over-escalate borderline requests.
  - Mitigation: include explicit near-threshold scenarios and tune with tests.
- [Risk] Policy text ambiguity may lead to inconsistent interpretation.
  - Mitigation: codify interpretations in OpenSpec scenarios and test fixtures.
- [Risk] Conflicting signals (for example, over budget plus near-threshold approvals) can be hard to rank.
  - Mitigation: define rule precedence and require rationale to cite decisive factors.

## Migration Plan

- Add/align request and recommendation models to spec.
- Implement or update tools to emit structured check outputs.
- Update agent orchestration to apply decision precedence and rationale rules.
- Implement fallback behavior for tool/data errors: surface error in tool output and force `escalate`
  when recommendation confidence is reduced by missing evidence.
- Add scenario-driven tests from spec requirements.
- Run `openspec validate add-procurement-intelligence-agent` and full pytest suite before review.

## Open Questions

- Should near-threshold escalation use a fixed percentage globally or be policy-specific per category?
- Should any compliance-flagged vendor always escalate, or can some categories deny directly?
- Should ambiguous expected outcomes in sample data become explicit policy exceptions?
