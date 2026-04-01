<!--
Sync Impact Report
- Version change: template -> 1.0.0
- Modified principles:
  - Template Principle 1 -> I. Spec-First Delivery
  - Template Principle 2 -> II. Independently Valuable Story Slices
  - Template Principle 3 -> III. Test-First Quality Gates
  - Template Principle 4 -> IV. Security, Privacy, and Auditability
  - Template Principle 5 -> V. Keep It Simple and Traceable
- Added sections:
  - Delivery Constraints
  - Development Workflow
- Removed sections:
  - None
- Templates requiring updates:
  - updated: .specify/templates/plan-template.md
  - updated: .specify/templates/spec-template.md
  - updated: .specify/templates/tasks-template.md
  - pending: .specify/templates/commands/*.md (directory not present in repository)
- Follow-up TODOs:
  - None
-->
# CRM_V0 Constitution

## Core Principles

### I. Spec-First Delivery
Every meaningful change MUST begin with a written specification, plan, and task
breakdown that stay aligned with this constitution. Implementation MAY begin
only after the feature intent, user impact, assumptions, and success criteria
are documented and any open questions are made explicit. Rationale: the project
is at an early stage, and disciplined specs reduce avoidable rework.

### II. Independently Valuable Story Slices
Each feature MUST be decomposed into user stories that can be implemented,
tested, and demonstrated independently. A P1 story MUST produce a usable MVP
without depending on lower-priority stories. Cross-story coupling MUST be
treated as an exception and justified in the implementation plan. Rationale:
incremental delivery keeps CRM development shippable and reviewable.

### III. Test-First Quality Gates
Tests are mandatory for behavior that can regress, especially workflows touching
customer data, permissions, integrations, calculations, and API contracts.
Implementers MUST define the verification approach before coding and MUST see
the relevant tests fail before relying on them as proof of completion.
Foundational infrastructure work MUST include validation coverage at the seam it
introduces. Rationale: CRM systems accumulate hidden workflow risk quickly, so
verification cannot be deferred.

### IV. Security, Privacy, and Auditability
Changes that store, expose, transform, or delete customer or operational data
MUST document access rules, data sensitivity, failure handling, and audit
expectations. Authentication, authorization, tenant boundaries, and data-change
logging MUST be considered explicitly for every affected feature. Secrets MUST
never be hard-coded, and production-impacting actions MUST be traceable.
Rationale: CRM software handles business-critical relationships and sensitive
records.

### V. Keep It Simple and Traceable
Designs MUST prefer the simplest solution that satisfies the current spec.
New abstractions, services, dependencies, or architectural layers require a
documented reason in the plan when a simpler alternative was rejected. Every
task, requirement, and implementation change SHOULD remain traceable back to a
user story or a constitutional obligation. Rationale: early complexity slows
delivery and obscures accountability.

## Delivery Constraints

- The repository MUST maintain a spec-driven workflow using `.specify/`
  artifacts as the source of truth for feature intent and delivery order.
- Every plan MUST include a constitution check covering spec completeness,
  story independence, test strategy, security/privacy impact, and simplicity.
- Every specification MUST state assumptions, edge cases, measurable success
  criteria, and any data entities or external dependencies it introduces.
- Every task list MUST include the validation work required by the affected
  story or foundational capability; testing cannot be treated as optional by
  default.
- If a change cannot satisfy one of these constraints, the deviation MUST be
  recorded in the plan's complexity tracking section and reviewed before
  implementation proceeds.

## Development Workflow

1. Capture the feature in `spec.md` with prioritized, independently testable
   user stories.
2. Produce `plan.md` with technical context, a constitution check, and any
   justified complexity.
3. Produce `tasks.md` organized by story, with validation tasks preceding or
   paired with implementation tasks.
4. Implement in small slices that preserve auditability and tenant-safe data
   handling.
5. Validate the affected stories and update any documentation or operational
   guidance required for handoff.

## Governance

This constitution supersedes conflicting workflow preferences in this
repository. Amendments MUST update dependent templates and documentation in the
same change when those artifacts encode constitutional guidance.

Versioning policy:
- MAJOR: Remove or redefine a principle or governance rule in a way that
  changes required team behavior.
- MINOR: Add a new principle or materially expand mandatory guidance.
- PATCH: Clarify wording, fix inconsistencies, or make non-semantic edits.

Compliance review expectations:
- Plans and task lists MUST be checked against this constitution before
  implementation begins.
- Pull requests or review equivalents MUST confirm that required specs, tests,
  and security/privacy considerations were addressed.
- Exceptions MUST be documented with rationale in the relevant plan.

**Version**: 1.0.0 | **Ratified**: 2026-04-01 | **Last Amended**: 2026-04-01
