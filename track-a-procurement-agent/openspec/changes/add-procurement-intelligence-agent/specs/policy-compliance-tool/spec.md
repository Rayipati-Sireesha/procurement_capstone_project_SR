## ADDED Requirements

### Requirement: Evaluate request against all eight policies
The system SHALL provide a tool named check_policy_compliance that evaluates each purchase request against POL-001 through POL-008 in mock_data/policies.json.

#### Scenario: Full policy set is evaluated
- **WHEN** check_policy_compliance is called with a valid purchase request
- **THEN** the tool evaluates all eight policy rules and returns all detected violations

### Requirement: Structured violation response format
Each policy violation SHALL include policy ID, violated rule text, and forced decision.

#### Scenario: Violation is reported
- **WHEN** one or more policies are violated
- **THEN** each violation entry includes policy_id, rule_description, and forced_decision with value deny or escalate

### Requirement: Forced decision mapping for policy violations
The tool SHALL map violated policies to forced decisions consistently.

#### Scenario: Deny policies are violated
- **WHEN** any of POL-001, POL-004, POL-005, POL-007, or POL-008 is violated
- **THEN** the corresponding violation forced_decision is deny

#### Scenario: Escalate policies are violated
- **WHEN** POL-003 or POL-006 is violated
- **THEN** the corresponding violation forced_decision is escalate

#### Scenario: Manager-approval non-compliance is detected
- **WHEN** POL-002 conditions are met and required manager approval is not documented
- **THEN** the tool includes a POL-002 violation with forced_decision escalate

### Requirement: No-violation response behavior
The tool SHALL return an empty violations list when no policy is violated.

#### Scenario: Compliant request
- **WHEN** check_policy_compliance finds no policy violations for the request
- **THEN** the tool returns an empty violations list

### Requirement: Policy compliance error behavior
The tool MUST return explicit errors when required policy or vendor data is unavailable.

#### Scenario: Policy data cannot be loaded
- **WHEN** check_policy_compliance cannot access policy definitions
- **THEN** the tool returns an error response with failure reason and does not return partial policy results

#### Scenario: Vendor data cannot be loaded
- **WHEN** check_policy_compliance cannot access vendor data needed by policy rules
- **THEN** the tool returns an error response with failure reason and does not return partial policy results
