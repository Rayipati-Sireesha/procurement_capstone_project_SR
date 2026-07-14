## ADDED Requirements

### Requirement: Vendor duplication lookup by vendor, category, and amount
The system SHALL provide a tool named check_vendor_duplication that accepts a vendor ID, purchase category, and request amount, then identifies active contracted vendors in the same category other than the selected vendor.

#### Scenario: Active conflicting vendors exist
- **WHEN** check_vendor_duplication is called with a vendor ID, category, and amount where one or more other active contracted vendors exist
- **THEN** the tool returns those conflicting vendor IDs and their contract details

#### Scenario: No active conflicting vendors exist
- **WHEN** check_vendor_duplication is called with a vendor ID, category, and amount where no other active contracted vendor exists
- **THEN** the tool returns an empty conflict list

### Requirement: Contract conflict response payload
The tool response SHALL include selected vendor ID, category, conflicting vendor IDs, and contract detail fields for each conflict.

#### Scenario: Conflict payload is returned
- **WHEN** one or more conflicts are found
- **THEN** each conflict entry includes vendor ID, vendor name, contract status, and active categories that establish the overlap

### Requirement: Vendor duplication error behavior
The tool MUST return explicit errors when required lookup inputs cannot be resolved.

#### Scenario: Requested vendor is unknown
- **WHEN** check_vendor_duplication is called with a vendor ID not present in vendor data
- **THEN** the tool returns an error with the unresolved vendor ID and no conflict entries

#### Scenario: Vendor data is unavailable
- **WHEN** vendor data cannot be loaded
- **THEN** the tool returns an error response containing failure reason and no conflict entries

### Requirement: POL-001 deny trigger reference
The tool SHALL expose POL-001 threshold context so callers can apply deny behavior when amount is above threshold and a conflict exists.

#### Scenario: Conflict exists above POL-001 threshold
- **WHEN** a request amount exceeds 25000.00 and check_vendor_duplication reports at least one active conflicting vendor in the category
- **THEN** the policy outcome for POL-001 is deny

#### Scenario: Conflict exists at or below POL-001 threshold
- **WHEN** a request amount is less than or equal to 25000.00 and check_vendor_duplication reports conflicts
- **THEN** the tool reports conflicts without forcing a deny from POL-001 threshold logic
