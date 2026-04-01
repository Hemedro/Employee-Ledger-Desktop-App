# Contract: Desktop Workflows

## Main Window Contract

### Layout Regions

| Region | Purpose |
|--------|---------|
| Employee List | Shows all active employees with current balance summary |
| Summary Panel | Shows totals for what the company owes and what employees owe |
| Transaction History | Shows line-by-line ledger entries for the selected employee |
| Filter Bar | Filters by date range, direction, status, and search text |
| Action Area | Provides actions to add transaction, settle transaction, edit transaction, export, and archive employee |

## Workflow 1: Create Employee

### Input

| Field | Required |
|-------|----------|
| Full Name | Yes |
| Code | No |
| Notes | No |

### Result

- Employee appears in the employee list immediately.
- A new empty ledger is available for transaction entry.

## Workflow 2: Add Transaction

### Input

| Field | Required | Rules |
|-------|----------|-------|
| Employee | Yes | Must be an existing account |
| Date | Yes | Valid date |
| Direction | Yes | `I owe employee` or `employee owes me` |
| Amount | Yes | Greater than zero |
| Description | Yes | Human-readable purpose |
| Receipt Reference | No | Manual note or file path |

### Result

- A new transaction line appears in history.
- Employee balance updates immediately.
- Transaction status starts as `open`.

## Workflow 3: Settle Transaction

### Input

| Field | Required | Rules |
|-------|----------|-------|
| Transaction | Yes | Must currently have open amount |
| Settlement Date | Yes | Valid date |
| Settlement Action | Yes | `paid`, `received`, or `receipt offset` |
| Settlement Amount | Yes | Greater than zero and not above open amount |
| Settlement Description | Yes | Required note |
| Receipt Reference | No | Manual note or file path |

### Result

- Settlement is saved as its own record.
- Transaction status updates to `partially_settled` or `settled`.
- Employee balance updates immediately.

## Workflow 4: Filter History

### Input

| Field | Required |
|-------|----------|
| Employee | No |
| Date From | No |
| Date To | No |
| Direction | No |
| Status | No |
| Search Text | No |

### Result

- History grid shows only matching transactions.
- Summary values reflect the filtered or selected employee context without
  losing the underlying line-level detail.
