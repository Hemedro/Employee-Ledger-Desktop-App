# Implementation Plan: Employee Ledger Desktop App

**Branch**: `001-employee-ledger` | **Date**: 2026-04-01 | **Spec**: [spec.md](D:/cms/CRM_V0/specs/001-employee-ledger/spec.md)
**Input**: Feature specification from `/specs/001-employee-ledger/spec.md`

## Summary

Build a simple single-user desktop ledger for an accountant to track employee
reimbursements and employee debts. The implementation will use a
standard-library-first Python desktop stack with local SQLite storage, a
transaction history UI, settlement workflows, date filtering, and CSV export
that opens cleanly in Excel.

## Technical Context

**Language/Version**: Python 3.12
**Primary Dependencies**: tkinter, sqlite3, csv, pathlib, datetime, decimal, uuid
**Storage**: Local SQLite database file with CSV export for Excel-compatible reporting and backup
**Testing**: pytest for unit, repository, and workflow-level integration tests
**Target Platform**: Windows desktop, single local workstation
**Project Type**: desktop application
**Performance Goals**: Open the app in under 3 seconds and load a person ledger with up to 10,000 transactions in under 2 seconds on a typical office workstation
**Constraints**: single user, offline-first, no encryption requirement, low setup complexity, local-file data storage, Excel-friendly export
**Scale/Scope**: 1 accountant, hundreds of employee accounts, tens of thousands of transaction and settlement lines over time

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Pass: The specification includes prioritized user stories with independent
  test value for ledger entry, settlement, and review workflows.
- Pass: Assumptions, edge cases, success criteria, and affected entities are
  explicit in the specification.
- Pass: Verification approach is defined in this plan through unit, repository,
  export, and workflow integration coverage.
- Pass: Security, privacy, and auditability impacts are documented with
  single-user local access, data validation, visible correction context, and
  settlement history.
- Pass: The design uses the simplest viable stack for a local desktop tool and
  avoids unnecessary services, cloud sync, or multi-user complexity.

## Project Structure

### Documentation (this feature)

```text
specs/001-employee-ledger/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── desktop-workflows.md
│   └── export-csv.md
└── tasks.md
```

### Source Code (repository root)

```text
src/
├── app.py
├── models/
│   ├── employee.py
│   ├── transaction.py
│   └── settlement.py
├── services/
│   ├── ledger_service.py
│   ├── settlement_service.py
│   └── export_service.py
├── repositories/
│   ├── employee_repository.py
│   ├── transaction_repository.py
│   └── settlement_repository.py
├── storage/
│   ├── database.py
│   └── migrations.py
└── ui/
    ├── main_window.py
    ├── account_list_panel.py
    ├── transaction_form.py
    ├── settlement_dialog.py
    └── filters_panel.py

tests/
├── contract/
│   └── test_export_csv_contract.py
├── integration/
│   ├── test_employee_ledger_workflow.py
│   └── test_settlement_workflow.py
└── unit/
    ├── test_balance_calculation.py
    ├── test_settlement_rules.py
    └── test_filtering_rules.py
```

**Structure Decision**: Use a single Python desktop project with separated UI,
service, repository, and storage layers. This keeps the app easy to understand
while preserving enough structure for testing and future maintenance.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Repository layer over direct UI-to-database calls | Needed to keep ledger rules testable and prevent business logic from spreading across UI handlers | Direct database access from the UI would be simpler at first but would make balance, settlement, and export rules harder to verify and maintain |
