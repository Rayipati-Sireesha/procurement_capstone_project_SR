## ADDED Requirements

### Requirement: Budget check tool contract
The system SHALL provide a tool named check_budget that accepts a cost center ID and requested amount.

#### Scenario: Tool receives valid budget inputs
- **WHEN** check_budget is called with a known cost center ID and numeric requested amount
- **THEN** the tool evaluates remaining budget and returns a structured result

### Requirement: Budget check return shape
The tool response MUST include `cost_center_id`, `requested_amount`, `remaining_budget`, `within_budget`, and `overage`.

#### Scenario: Request is within budget
- **WHEN** requested_amount is less than or equal to remaining_budget
- **THEN** the tool returns `within_budget = true` and `overage = 0`

#### Scenario: Request exceeds budget
- **WHEN** requested_amount is greater than remaining_budget
- **THEN** the tool returns `within_budget = false` and `overage` equal to the amount above remaining budget

### Requirement: Budget check error behavior
The tool MUST return explicit errors when budget data cannot be resolved.

#### Scenario: Cost center is unknown
- **WHEN** check_budget is called with a cost center ID not present in budget data
- **THEN** the tool returns an error containing the unresolved cost center ID

#### Scenario: Budget data is unavailable
- **WHEN** budget data cannot be loaded
- **THEN** the tool returns an error response containing failure reason
