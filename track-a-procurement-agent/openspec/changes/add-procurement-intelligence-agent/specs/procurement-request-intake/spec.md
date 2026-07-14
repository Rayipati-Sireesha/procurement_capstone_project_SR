## ADDED Requirements

### Requirement: Purchase request intake contract
The system SHALL accept purchase requests only when all required fields are present and type-valid for procurement evaluation.

#### Scenario: Valid request is accepted
- **WHEN** a request includes required fields (`request_id`, `requestor`, `cost_center_id`, `vendor_name`, `vendor_id`, `category`, `item_description`, `quantity`, `unit_price`, `total_amount`)
- **THEN** the system validates the request and makes it available for check execution

#### Scenario: Invalid request is rejected
- **WHEN** a request omits a required field or provides an invalid type
- **THEN** the system rejects evaluation and returns a validation error with the missing or invalid field name

### Requirement: Request schema field coverage
The PurchaseRequest specification MUST represent every field present in `mock_data/requests.json`,
including runtime-evaluated fields and fixture-label metadata fields.

#### Scenario: Runtime fields are represented
- **WHEN** PurchaseRequest is defined
- **THEN** it includes `request_id`, `requestor`, `cost_center_id`, `vendor_name`, `vendor_id`,
	`category`, `item_description`, `quantity`, `unit_price`, and `total_amount`

#### Scenario: Fixture label fields are represented as optional metadata
- **WHEN** sample fixture fields `expected_outcome` and `outcome_reason` appear in input data
- **THEN** the schema accepts them as optional metadata fields that do not drive runtime decisions

### Requirement: Numeric validator guidance
The PurchaseRequest specification MUST define numeric validation constraints suitable for Pydantic
validators.

#### Scenario: Numeric bounds are enforced
- **WHEN** PurchaseRequest validates numeric fields
- **THEN** `quantity` MUST be an integer greater than 0, `unit_price` MUST be greater than 0,
	and `total_amount` MUST be greater than 0

#### Scenario: Monetary consistency check is enforced
- **WHEN** PurchaseRequest validates a request
- **THEN** `total_amount` SHOULD match `quantity * unit_price` within a small tolerance suitable for
	currency rounding

### Requirement: Labeled training fields are not used for runtime decisioning
The system SHALL ignore dataset labeling fields when computing runtime recommendations.

#### Scenario: Request includes expected outcome labels
- **WHEN** a request payload includes `expected_outcome` or `outcome_reason`
- **THEN** the system does not use those fields in check logic or recommendation selection
