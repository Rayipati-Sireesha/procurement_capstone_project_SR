## ADDED Requirements

### Requirement: Near-threshold requests are escalation candidates
The system SHALL escalate requests that are within a configured near-threshold band of director approval limits when no hard deny is triggered.

#### Scenario: Request is near director threshold
- **WHEN** request total is within the configured near-threshold band of a director-approval threshold and checks do not produce deny
- **THEN** the system returns `escalate` with rationale citing threshold proximity

### Requirement: Compliance-flagged vendors trigger escalation or denial by rule
The system SHALL apply explicit risk handling for compliance-flagged vendors based on configured policy rule outcomes.

#### Scenario: Vendor has compliance flag
- **WHEN** the selected vendor has compliance flag set to true
- **THEN** the system returns the configured risk outcome (`escalate` or `deny`) and cites vendor compliance status in rationale

### Requirement: Ambiguous sample patterns remain deterministic
The system SHALL produce deterministic outputs for ambiguous pattern requests by applying configured rule precedence and documenting rationale.

#### Scenario: Ambiguous request conditions
- **WHEN** request conditions match more than one plausible business interpretation
- **THEN** the system applies precedence rules and returns one deterministic recommendation with rationale explaining the tie-break decision
