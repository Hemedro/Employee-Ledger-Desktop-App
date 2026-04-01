# Contract: CSV Export

## Purpose

Define the stable CSV columns for exporting filtered ledger history to Excel or
other spreadsheet tools.

## File Rules

- Encoding: UTF-8
- Delimiter: comma
- Header row: required
- One row per transaction in the exported view
- Date format: `YYYY-MM-DD`
- Decimal format: standard decimal string with 2 fractional digits

## Required Columns

| Column | Description |
|--------|-------------|
| employee_name | Employee account display name |
| transaction_id | Internal unique identifier |
| transaction_date | Original transaction date |
| direction | `payable_to_employee` or `receivable_from_employee` |
| original_amount | Original transaction amount |
| open_amount | Remaining unresolved amount |
| status | `open`, `partially_settled`, or `settled` |
| description | Original transaction description |
| receipt_reference | Manual note, reference number, or file path |
| last_settlement_date | Most recent settlement date, if any |
| total_settled_amount | Sum of settlements applied to the transaction |
| balance_direction | Current direction of the employee balance |
| employee_current_balance | Current net outstanding balance for the employee |

## Export Guarantees

- Export respects the currently selected filters.
- Export preserves chronological ordering used in the active view.
- Empty optional values are exported as blank cells.
- Export never mutates stored transaction or settlement data.
