# Feature Specification: Employee Ledger Desktop App

**Feature Branch**: `001-employee-ledger`
**Created**: 2026-04-01
**Status**: Draft
**Input**: User description: "BUILD APP for me that i record people on it and for every person i record that ( i am accountant and they are employee) they give me recite like medical staff i take it and record the amount on it in that system as i owe him that money and the amount and the date and decription and in other hand some people i give them money so they owe me and when they get the money back or give me recite with the stuff they bout i subtract that each transaction has its own line so i can see history each person has its account on the system so i can see all his transactions can filter by date can press on a trasnaction owe and mark as paid and for lending can mark as recived and add descrition for both i am the only user will use this app will be desktop app no encyribtion needed need it simble even if the db is excel based you will make deep search online on my situation might somone has a similer problem so you can learn from it and look ahead may a feature i need didnt mension"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Track People and Their Balances (Priority: P1)

As the accountant, I want to create a separate account for each employee and
record every money movement on its own line so that I can always see what I owe
them or what they owe me.

**Why this priority**: Without person accounts and transaction lines, the app
has no usable value.

**Independent Test**: Create two employee accounts, enter multiple transactions
for each, and confirm that each person shows the correct transaction list and
current balance without needing any other story.

**Acceptance Scenarios**:

1. **Given** an employee does not yet exist, **When** I create their account,
   **Then** the system adds a dedicated ledger for that person.
2. **Given** an employee account exists, **When** I record a transaction with
   date, amount, direction, and description, **Then** it appears as a separate
   line in that person's history and updates the balance.
3. **Given** a person has multiple transactions, **When** I open their account,
   **Then** I can see the full history in date order and the current outstanding
   balance.
4. **Given** an employee has both amounts I owe them and amounts they owe me,
   **When** I open that employee account, **Then** I can see the full line
   history and one net current balance that reflects both directions together.

---

### User Story 2 - Settle What Is Owed (Priority: P2)

As the accountant, I want to mark amounts as paid or received, including partial
settlements and notes, so that the ledger reflects what is still outstanding.

**Why this priority**: Recording debt without being able to settle it would make
the ledger incomplete and unreliable.

**Independent Test**: Record an amount owed to an employee and an amount owed by
another employee, then mark one as fully settled and the other as partially
settled, confirming the remaining balances and settlement notes update
correctly.

**Acceptance Scenarios**:

1. **Given** a transaction is still open, **When** I mark an owed amount as
   paid, **Then** the transaction status changes and the employee balance is
   reduced by the settled amount.
2. **Given** an employee owes me money, **When** I mark money as received or
   record a receipt that reduces the debt, **Then** the remaining amount owed is
   recalculated correctly.
3. **Given** I add a settlement note, **When** I later review the transaction,
   **Then** I can see when it was settled and the description entered for that
   settlement.
4. **Given** the settlement amount exactly matches the remaining open amount,
   **When** I save the settlement, **Then** the transaction becomes fully
   settled with zero remaining balance.

---

### User Story 3 - Review, Filter, and Share Records (Priority: P3)

As the accountant, I want to filter transaction history by date and status and
prepare records for review outside the app so that I can answer questions and
close periods faster.

**Why this priority**: Once the ledger is in active use, quickly finding and
sharing the right records becomes important for daily bookkeeping.

**Independent Test**: Populate the system with transactions across multiple
dates and statuses, then filter the records and confirm the view only shows the
matching entries and totals.

**Acceptance Scenarios**:

1. **Given** the ledger contains transactions across many dates, **When** I
   filter by date range, **Then** only matching transactions are shown.
2. **Given** the ledger contains open and settled transactions, **When** I
   filter by status or direction, **Then** I can isolate what I still owe or
   what is still owed to me.
3. **Given** I need to review records outside the app, **When** I export a
   filtered list, **Then** the exported result preserves transaction details and
   balances for the selected view.
4. **Given** an employee account is archived, **When** I review history or
   exports, **Then** the archived account's past transactions remain available
   without appearing in the default active-employee list.

### Edge Cases

- A transaction amount is zero, negative, or missing.
- A settlement amount is larger than the remaining open amount.
- An employee has transactions in both directions at the same time.
- Multiple transactions occur for the same person on the same date.
- A receipt exists physically, but no digital image or file is attached.
- A transaction was entered with the wrong description or date and needs a
  correction without losing history context.
- A filter returns no matching transactions for the selected period.
- A settlement amount exactly matches the remaining open amount.
- An archived employee still has historical transactions that must remain
  visible in reports.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST allow the accountant to create, rename, view, and
  archive an employee account.
- **FR-001a**: Employee account create and edit flows MUST support a required
  full name plus optional code and notes fields.
- **FR-002**: The system MUST maintain a separate ledger for each employee.
- **FR-003**: The system MUST allow the accountant to record a new transaction
  with transaction date, employee, amount, direction, description, and status.
- **FR-004**: The system MUST support at least two transaction directions:
  "I owe the employee" and "the employee owes me."
- **FR-005**: The system MUST store each recorded transaction as a separate line
  item in history.
- **FR-006**: The system MUST show the current balance for each employee based on
  all recorded transactions and settlements.
- **FR-006a**: Current balance MUST mean one net outstanding amount per employee
  after combining all open payable-to-employee and receivable-from-employee
  amounts; the summary MUST also show which direction the net balance favors.
- **FR-007**: The system MUST allow the accountant to open an employee account
  and view all transactions for that person in a single history view.
- **FR-008**: The system MUST allow the accountant to mark an open payable
  transaction as paid and record the settlement date and settlement description.
- **FR-009**: The system MUST allow the accountant to mark an open receivable
  transaction as received and record the settlement date and settlement
  description.
- **FR-010**: The system MUST support partial settlement so the remaining open
  balance stays visible until fully resolved.
- **FR-011**: The system MUST prevent a settlement amount from exceeding the
  outstanding amount on the transaction.
- **FR-012**: The system MUST distinguish between open, partially settled, and
  fully settled transactions.
- **FR-012a**: A transaction MUST become fully settled automatically when a
  settlement reduces its remaining open amount to exactly zero.
- **FR-013**: The system MUST allow the accountant to filter transactions by
  date range.
- **FR-014**: The system MUST allow the accountant to filter transactions by
  employee, direction, and settlement status.
- **FR-015**: The system MUST show transaction history in a clear chronological
  format that preserves separate line items.
- **FR-015a**: The default history order MUST be newest date first, and when
  multiple transactions share the same date, the most recently created record
  MUST appear first.
- **FR-016**: The system MUST provide an optional place to record receipt
  evidence, such as a note, reference number, or attached file, for a
  transaction or settlement.
- **FR-016a**: Manual note or reference entry and local file attachment MUST be
  treated as equally valid forms of receipt evidence; neither is required if
  the accountant chooses not to store evidence for that entry.
- **FR-017**: The system MUST update employee balances immediately after a new
  transaction, edit, or settlement is saved.
- **FR-018**: The system MUST allow the accountant to correct an existing
  transaction while preserving enough context to understand that a change was
  made.
- **FR-018a**: If a transaction has no settlements yet, the accountant MAY edit
  its date, amount, direction, description, and receipt evidence.
- **FR-018b**: If a transaction already has one or more settlements, the
  accountant MAY edit only the description, receipt evidence, and correction
  note unless all settlements are first removed or reversed.
- **FR-018c**: Any edit to an existing transaction MUST store visible correction
  context including when it was changed and the correction note entered by the
  accountant.
- **FR-019**: The system MUST provide a summary view showing which employees have
  outstanding balances and in which direction.
- **FR-019a**: When an employee has transactions in both directions, the account
  history MUST still show all line items separately while the summary shows the
  single net outstanding balance and its direction.
- **FR-020**: The system MUST allow the accountant to export transaction history
  for reporting or backup.
- **FR-020a**: Export MUST support all employees, a single selected employee,
  and the currently filtered transaction view.
- **FR-020b**: Archived employee transactions MUST remain available in exports
  when the export scope includes them.
- **FR-020c**: The app MUST retain local ledger records until the accountant
  explicitly deletes the data file, and CSV export MUST be suitable for periodic
  manual backup.

### Key Entities *(include if feature involves data)*

- **Employee Account**: A person-specific ledger containing identity details,
  account status, full name, optional code, optional notes, current net balance,
  and related transactions.
- **Transaction**: A dated line item recording an amount, direction,
  description, receipt evidence reference, open amount, and settlement status.
- **Settlement**: A full or partial resolution entry tied to an existing
  transaction, including settled amount, settled date, and settlement
  description.
- **Ledger Filter**: A saved or temporary set of criteria used to narrow the
  displayed transaction history by date, employee, direction, or status.

## Security & Privacy Considerations *(mandatory when data, access, or integrations are affected)*

- **Access Control**: The app is intended for a single local accountant user
  only, with no shared-user workflows in scope.
- **Data Sensitivity**: The system handles employee names, payment amounts,
  reimbursement reasons, and receipt-related notes or references.
- **Auditability**: The system should preserve transaction lines, settlement
  dates, settlement descriptions, and visible correction context so that ledger
  changes can be understood later without silently replacing prior meaning.
- **Failure Handling**: The system must reject invalid amounts and dates, block
  over-settlement, and keep existing records unchanged if a save fails.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The accountant can create a new employee account and record the
  first transaction for that person in under 1 minute.
- **SC-002**: The accountant can open any employee account and understand the
  current balance and full transaction history in under 10 seconds.
- **SC-003**: 100% of recorded transactions visibly show amount, date,
  direction, status, and description in the history view.
- **SC-004**: The accountant can filter a date range and retrieve the matching
  transactions for review in under 15 seconds.
- **SC-005**: Settling a transaction updates the remaining employee balance
  immediately and correctly every time.
- **SC-006**: Exported records include enough transaction detail to review the
  selected ledger activity outside the app without reopening the system.

## Assumptions

- The app will be used by one accountant on one device, so multi-user access,
  role management, and approval workflows are out of scope.
- The app is intended for desktop use only in this version.
- Data privacy protections should be sensible for a local bookkeeping tool, but
  encryption, cloud sync, and advanced compliance controls are out of scope.
- The app should stay simple and usable even for a small local bookkeeping
  practice with modest transaction volume.
- Employees may submit either money back or receipts that reduce an amount they
  owe, so the system needs settlement records that support both cases.
- The accountant may want either a digital attachment or a manual receipt note,
  so the app should not require attached files for every transaction.
- Periodic export is treated as both a reporting aid and a practical backup
  mechanism for this version.
- Archived accounts are hidden from the default active-account list but remain
  available in historical review and export scope when requested.
