# Data Model: Employee Ledger Desktop App

## EmployeeAccount

**Purpose**: Represents a single employee ledger owned by the accountant.

### Fields

| Field | Type | Required | Rules |
|-------|------|----------|-------|
| id | UUID | Yes | Generated once and never changed |
| full_name | String | Yes | 1-120 characters, unique among active accounts |
| code | String | No | Optional short internal reference |
| notes | String | No | Free-form account note |
| is_archived | Boolean | Yes | Defaults to `false` |
| current_balance | Decimal | Yes | Derived from transactions and settlements |
| balance_direction | Enum | Yes | `company_owes_employee`, `employee_owes_company`, `settled` |
| created_at | Datetime | Yes | Set on creation |
| updated_at | Datetime | Yes | Updated on every account change |

### Relationships

- One employee account has many transactions.

## Transaction

**Purpose**: Stores the original financial line entered by the accountant.

### Fields

| Field | Type | Required | Rules |
|-------|------|----------|-------|
| id | UUID | Yes | Generated once |
| employee_id | UUID | Yes | Must reference an existing employee |
| transaction_date | Date | Yes | Cannot be blank |
| direction | Enum | Yes | `payable_to_employee` or `receivable_from_employee` |
| category | Enum | No | Optional: `medical`, `advance`, `purchase`, `other` |
| amount | Decimal | Yes | Must be greater than zero |
| description | String | Yes | 1-500 characters |
| receipt_reference | String | No | Manual reference number, note, or local file path |
| status | Enum | Yes | `open`, `partially_settled`, `settled` |
| open_amount | Decimal | Yes | Starts equal to amount, cannot go below zero |
| correction_note | String | No | Required when an existing transaction is edited |
| created_at | Datetime | Yes | Set on creation |
| updated_at | Datetime | Yes | Updated on edits and settlement changes |

### Relationships

- One transaction belongs to one employee account.
- One transaction has many settlements.

### Validation Rules

- `amount > 0`
- `open_amount >= 0`
- `open_amount <= amount`
- `status = settled` only when `open_amount = 0`
- `status = open` only when `open_amount = amount`

## Settlement

**Purpose**: Records a full or partial resolution against an existing
transaction.

### Fields

| Field | Type | Required | Rules |
|-------|------|----------|-------|
| id | UUID | Yes | Generated once |
| transaction_id | UUID | Yes | Must reference an existing transaction |
| settlement_date | Date | Yes | Cannot be blank |
| settlement_type | Enum | Yes | `paid`, `received`, `receipt_offset` |
| amount | Decimal | Yes | Must be greater than zero and not exceed transaction open amount at save time |
| description | String | Yes | 1-500 characters |
| receipt_reference | String | No | Manual note, number, or file path |
| created_at | Datetime | Yes | Set on creation |

### Validation Rules

- `amount > 0`
- Sum of settlements for a transaction cannot exceed `transaction.amount`
- `receipt_offset` is only valid for receivable transactions

## LedgerFilter

**Purpose**: Captures criteria used to query the transaction history view.

### Fields

| Field | Type | Required | Rules |
|-------|------|----------|-------|
| employee_id | UUID | No | Empty means all employees |
| date_from | Date | No | Inclusive lower bound |
| date_to | Date | No | Inclusive upper bound |
| direction | Enum | No | Optional filter on transaction direction |
| status | Enum | No | Optional filter on settlement status |
| text_search | String | No | Optional search across descriptions and references |

## Derived Calculations

### Employee Balance

- `payable_to_employee` transaction contributes a positive company liability.
- `receivable_from_employee` transaction contributes a positive employee debt.
- Settlements reduce the open amount of their linked transaction.
- The employee account summary shows:
  - net amount outstanding
  - balance direction
  - counts of open and settled transactions

## State Transitions

### Transaction Status

`open -> partially_settled -> settled`

- A new transaction starts as `open`.
- After a settlement smaller than the open amount, status becomes
  `partially_settled`.
- After settlements reduce `open_amount` to zero, status becomes `settled`.
- Editing amount or direction on a transaction with settlements requires a
  correction note and recalculation safeguards.
