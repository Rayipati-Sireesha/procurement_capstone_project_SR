## ADDED Requirements

### Requirement: Recommendation output contract
The system SHALL produce exactly one recommendation with value `approve`, `deny`, or `escalate` and a non-empty rationale.

#### Scenario: Final recommendation is emitted
- **WHEN** all check outputs are aggregated
- **THEN** the system returns one recommendation in the allowed set and a non-empty rationale string

#### Scenario: Rationale is not blank
- **WHEN** recommendation output is produced
- **THEN** rationale MUST contain at least one non-whitespace character

### Requirement: Deterministic decision precedence
The system SHALL apply deterministic precedence: escalate signals first, then deny signals, then approve.

#### Scenario: Escalate and deny signals both exist
- **WHEN** check outputs include at least one deny signal and at least one escalate signal
- **THEN** the system returns `escalate` and rationale cites the decisive escalation condition

#### Scenario: Only deny signals exist
- **WHEN** check outputs include one or more deny signals and no escalate signals
- **THEN** the system returns `deny` and rationale cites the deny condition

#### Scenario: No deny or escalate signals exist
- **WHEN** all checks pass with no escalations
- **THEN** the system returns `approve` and rationale cites key pass evidence
