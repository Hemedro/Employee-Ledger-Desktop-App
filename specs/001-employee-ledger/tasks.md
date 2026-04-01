---

description: "Task list for Employee Ledger Desktop App implementation"
---

# Tasks: Employee Ledger Desktop App

**Input**: Design documents from `/specs/001-employee-ledger/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Include the test and validation tasks required by the constitution and
the feature's risk profile. For ledger behavior, data handling, settlements,
filters, and export contracts, tests are required by default.

**Organization**: Tasks are grouped by user story to enable independent
implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths below use the structure defined in `plan.md`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directories and package markers under `src/` and `tests/`
- [x] T002 Create project dependency and test bootstrap files in `requirements-dev.txt` and `pytest.ini`
- [x] T003 [P] Add application entrypoint skeleton in `src/app.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Define database connection, schema bootstrap, and migration runner in `src/storage/database.py` and `src/storage/migrations.py`
- [x] T005 [P] Implement shared domain enums and money/date helpers in `src/models/common.py`
- [x] T006 [P] Implement foundational employee, transaction, and settlement models in `src/models/employee.py`, `src/models/transaction.py`, and `src/models/settlement.py`
- [x] T007 Implement repository base behavior and shared row-mapping utilities in `src/repositories/base_repository.py`
- [x] T008 [P] Implement employee repository CRUD and archive support in `src/repositories/employee_repository.py`
- [x] T009 [P] Implement transaction repository persistence and history queries in `src/repositories/transaction_repository.py`
- [x] T010 [P] Implement settlement repository persistence and lookup rules in `src/repositories/settlement_repository.py`
- [x] T011 Implement ledger balance calculation and audit-aware update helpers in `src/services/ledger_service.py`
- [x] T012 Implement application-level error handling and validation message helpers in `src/ui/error_handlers.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Track People and Their Balances (Priority: P1) MVP

**Goal**: Let the accountant create employee accounts, enter ledger transactions,
and view per-person history with current balances.

**Independent Test**: Create two employees, record multiple transactions for
each, and confirm each account shows the correct line-by-line history and
balance without relying on settlement or export features.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Add unit tests for balance calculation and transaction validation in `tests/unit/test_balance_calculation.py`
- [x] T014 [P] [US1] Add integration test for employee account and transaction history workflow in `tests/integration/test_employee_ledger_workflow.py`

### Implementation for User Story 1

- [x] T015 [P] [US1] Implement employee account service workflows in `src/services/employee_service.py`
- [x] T016 [US1] Implement transaction creation and account-history query workflows in `src/services/ledger_service.py`
- [x] T017 [P] [US1] Implement employee list and balance summary panel in `src/ui/account_list_panel.py`
- [x] T018 [P] [US1] Implement transaction entry form in `src/ui/transaction_form.py`
- [x] T019 [US1] Implement main window layout and employee ledger history view in `src/ui/main_window.py`
- [x] T020 [US1] Wire entrypoint startup and local database initialization in `src/app.py`
- [x] T021 [US1] Add visible correction-note support for transaction edits in `src/services/ledger_service.py` and `src/ui/transaction_form.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Settle What Is Owed (Priority: P2)

**Goal**: Let the accountant mark payables as paid and receivables as received,
including partial settlements with notes and receipt references.

**Independent Test**: Starting from an existing employee ledger, settle one
transaction fully and another partially, then confirm statuses, remaining open
amounts, and settlement notes are correct.

### Tests for User Story 2

- [x] T022 [P] [US2] Add unit tests for settlement validation and over-settlement blocking in `tests/unit/test_settlement_rules.py`
- [x] T023 [P] [US2] Add integration test for settlement workflow in `tests/integration/test_settlement_workflow.py`

### Implementation for User Story 2

- [x] T024 [US2] Implement settlement creation and transaction status transition rules in `src/services/settlement_service.py`
- [x] T025 [P] [US2] Implement settlement dialog UI in `src/ui/settlement_dialog.py`
- [x] T026 [US2] Integrate settle-as-paid and settle-as-received actions into `src/ui/main_window.py`
- [x] T027 [US2] Add receipt-reference capture for settlements in `src/services/settlement_service.py` and `src/ui/settlement_dialog.py`
- [x] T028 [US2] Update ledger history display to show open, partial, and settled states in `src/ui/main_window.py`

**Checkpoint**: At this point, User Stories 1 and 2 should both work independently

---

## Phase 5: User Story 3 - Review, Filter, and Share Records (Priority: P3)

**Goal**: Let the accountant filter records by date and status, review
outstanding balances quickly, and export filtered history for outside use.

**Independent Test**: Populate the ledger across multiple employees, dates, and
statuses, apply filters, and export the result to verify the visible history and
CSV output match.

### Tests for User Story 3

- [x] T029 [P] [US3] Add unit tests for filter logic in `tests/unit/test_filtering_rules.py`
- [x] T030 [P] [US3] Add contract test for CSV export columns and formatting in `tests/contract/test_export_csv_contract.py`

### Implementation for User Story 3

- [x] T031 [US3] Implement ledger filter query support in `src/services/ledger_service.py`
- [x] T032 [P] [US3] Implement filter controls UI in `src/ui/filters_panel.py`
- [x] T033 [US3] Implement CSV export workflow in `src/services/export_service.py`
- [x] T034 [US3] Integrate filtering and export actions into `src/ui/main_window.py`
- [x] T035 [US3] Add summary totals for outstanding balances by direction in `src/ui/main_window.py`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Add quickstart-aligned smoke data setup helper in `src/services/demo_data_service.py`
- [x] T037 Refine validation messages, empty states, and no-results UX in `src/ui/main_window.py`, `src/ui/transaction_form.py`, and `src/ui/settlement_dialog.py`
- [x] T038 [P] Document local run, test, and export workflow in `README.md`
- [x] T039 Run full quickstart validation and test suite updates in `specs/001-employee-ledger/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational completion
- **User Story 2 (Phase 4)**: Depends on Foundational completion and reuses ledger foundations from User Story 1
- **User Story 3 (Phase 5)**: Depends on Foundational completion and benefits from User Story 1 ledger views
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational - Uses the transaction and history capabilities delivered in US1
- **User Story 3 (P3)**: Can start after Foundational - Uses the ledger and summary views from US1 and should remain testable on its own

### Within Each User Story

- Tests MUST be written and fail before implementation is treated as complete
- Models and repositories before service orchestration
- Services before UI wiring
- Core implementation before polish within the story
- Story complete before moving to the next priority for MVP-first delivery

### Parallel Opportunities

- `T003` can run in parallel with `T002` after directories exist
- `T005`, `T006`, `T008`, `T009`, and `T010` can run in parallel after `T004`
- `T013` and `T014` can run in parallel for User Story 1
- `T017` and `T018` can run in parallel once User Story 1 services are stable
- `T022` and `T023` can run in parallel for User Story 2
- `T029` and `T030` can run in parallel for User Story 3
- `T032` and `T033` can run in parallel once filter and export service contracts are clear

---

## Parallel Example: User Story 1

```text
Task: "Add unit tests for balance calculation and transaction validation in tests/unit/test_balance_calculation.py"
Task: "Add integration test for employee account and transaction history workflow in tests/integration/test_employee_ledger_workflow.py"
Task: "Implement employee list and balance summary panel in src/ui/account_list_panel.py"
Task: "Implement transaction entry form in src/ui/transaction_form.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Run `tests/unit/test_balance_calculation.py` and `tests/integration/test_employee_ledger_workflow.py`
5. Demo the app with employee accounts, transaction entry, and balance history

### Incremental Delivery

1. Setup plus Foundational -> shared ledger core ready
2. Add User Story 1 -> validate account tracking MVP
3. Add User Story 2 -> validate settlement and debt resolution
4. Add User Story 3 -> validate filters, summaries, and export
5. Finish with polish and documentation

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup plus Foundational together
2. Once Foundational is done:
   Developer A: User Story 1 UI and ledger history
   Developer B: User Story 2 settlement workflow
   Developer C: User Story 3 filtering and export
3. Merge story slices after each independent validation checkpoint

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to a specific user story for traceability
- Each user story should be independently completable and testable
- All tasks include exact file paths
- MVP scope is User Story 1
- Avoid vague tasks, same-file conflicts, and cross-story dependencies that break independence
