## ADDED Requirements

### Requirement: Vendor risk profile assessment
The system SHALL provide a tool named assess_risk that accepts a vendor ID and returns compliance flag status, contract status, and computed risk level.

#### Scenario: Known vendor risk is returned
- **WHEN** assess_risk is called with a vendor ID that exists in vendor data
- **THEN** the tool returns compliance_flag, contract_status, and risk_level

### Requirement: Risk level domain and determinism
The computed risk_level SHALL be one of low, medium, high, or critical and SHALL be deterministic for identical inputs.

#### Scenario: Risk level value is valid
- **WHEN** assess_risk computes a risk profile
- **THEN** risk_level is exactly one of low, medium, high, or critical

#### Scenario: Same input returns same level
- **WHEN** assess_risk is called repeatedly with unchanged vendor data for the same vendor ID
- **THEN** the returned risk_level remains the same

### Requirement: Baseline risk mapping from compliance and contract status
The tool SHALL compute risk level from vendor compliance and contract states using explicit precedence.

#### Scenario: Compliance-flagged vendor with expired contract
- **WHEN** compliance_flag is true and contract_status is expired
- **THEN** risk_level is critical

#### Scenario: Compliance-flagged vendor with active contract
- **WHEN** compliance_flag is true and contract_status is active
- **THEN** risk_level is critical

#### Scenario: Non-flagged vendor with expired contract
- **WHEN** compliance_flag is false and contract_status is expired
- **THEN** risk_level is high

#### Scenario: Non-flagged vendor with no contract
- **WHEN** compliance_flag is false and contract_status is none
- **THEN** risk_level is medium

#### Scenario: Non-flagged vendor with active contract
- **WHEN** compliance_flag is false and contract_status is active
- **THEN** risk_level is low

### Requirement: Unknown vendor handling
The tool SHALL return an explicit error outcome when vendor ID is not found.

#### Scenario: Vendor ID does not exist
- **WHEN** assess_risk is called with an unknown vendor ID
- **THEN** the tool returns a not-found error, includes the unresolved vendor ID, and does not return a computed risk profile
