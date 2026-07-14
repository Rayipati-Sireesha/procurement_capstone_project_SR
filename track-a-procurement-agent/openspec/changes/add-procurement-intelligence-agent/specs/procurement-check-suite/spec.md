## ADDED Requirements

### Requirement: Mandatory four-check execution
The system SHALL execute budget check, policy compliance check, vendor duplication check, and risk assessment for every valid purchase request.

#### Scenario: All checks run for a valid request
- **WHEN** a valid purchase request is submitted
- **THEN** the system runs all four checks and returns structured results for each check

#### Scenario: Tool names are fixed
- **WHEN** the check suite is invoked
- **THEN** the executed tools MUST be named exactly `check_budget`, `check_vendor_duplication`,
  `check_policy_compliance`, and `assess_risk`

### Requirement: Budget check uses cost center budget data
The system SHALL compare request total amount with available budget for the request cost center and return pass/fail evidence.

#### Scenario: Budget overage is detected
- **WHEN** `total_amount` exceeds remaining budget for the request cost center
- **THEN** the budget check returns fail with available and requested amounts

### Requirement: Vendor duplication check enforces contracted-vendor policy context
The system SHALL detect high-value requests that bypass available active contracted vendors in the same category.

#### Scenario: Contracted vendor bypass is detected
- **WHEN** a request is above the policy threshold and an active contracted vendor exists in the same category but is not selected
- **THEN** the vendor duplication check returns fail with selected vendor and contracted alternatives

### Requirement: Check failures are reported explicitly
The system SHALL surface tool/check execution errors in structured check output.

#### Scenario: Check tool raises an exception
- **WHEN** one check fails during execution
- **THEN** the system marks that check as errored and includes the error message in the result payload

### Requirement: Error fallback behavior
When one or more required check outputs are errored or unavailable, the system MUST preserve errors in
the aggregated evidence and force an escalation-capable decision path.

#### Scenario: Evidence is incomplete due to tool errors
- **WHEN** any required tool output includes an error condition
- **THEN** aggregated check results include the tool error and the decisioning stage treats the request
	as escalation-required unless a stricter hard block rule is configured
