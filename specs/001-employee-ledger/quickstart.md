# Quickstart: Employee Ledger Desktop App

## Goal

Run the local desktop app, create employee accounts, record transactions,
settle what is owed, and export filtered history.

## Prerequisites

- Python 3.12 installed
- Tkinter available in the Python installation

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pytest
```

## Run the App

```powershell
python src/app.py
```

## Core User Flow

1. Create an employee account from the main window.
2. Select the employee from the account list.
3. Add a transaction with date, amount, direction, and description.
4. Optionally add a receipt reference or local file path.
5. Review the running balance and transaction history for that employee.
6. Open an outstanding transaction and record a full or partial settlement.
7. Filter by date, employee, direction, or status.
8. Export the current filtered result to CSV for Excel review or backup.

## Test the App

```powershell
pytest
```

## Example Acceptance Smoke Test

1. Create employee `Ali Hassan`.
2. Add a payable transaction for a medical receipt on `2026-04-01` for `150.00`.
3. Confirm the employee ledger shows one open transaction and the correct
   company liability.
4. Mark `50.00` as paid with a settlement description.
5. Confirm the transaction becomes partially settled and the remaining open
   amount becomes `100.00`.
6. Export the filtered employee ledger and confirm the CSV includes both the
   original transaction and the settlement-aware balance state.
