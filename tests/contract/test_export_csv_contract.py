import csv
from pathlib import Path

from repositories.employee_repository import EmployeeRepository
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.export_service import ExportService
from services.ledger_service import LedgerService
from storage.database import init_database


def test_export_csv_contract():
    connection = init_database(":memory:")
    employee_repo = EmployeeRepository(connection)
    transaction_repo = TransactionRepository(connection)
    employee_service = EmployeeService(employee_repo)
    ledger_service = LedgerService(employee_repo, transaction_repo)
    export_service = ExportService(ledger_service, employee_repo)

    employee_id = employee_service.create_employee("Ali Hassan")
    ledger_service.create_transaction(
        employee_id=employee_id,
        transaction_date="2026-04-01",
        amount="150.00",
        direction="payable_to_employee",
        description="Medical reimbursement",
        receipt_reference="MED-001",
    )

    output = export_service.export_transactions(str(Path.cwd() / "export_test.csv"), employee_id=employee_id)
    rows = list(csv.DictReader(output.open("r", encoding="utf-8")))

    assert rows
    assert rows[0].keys() == {
        "employee_name",
        "transaction_id",
        "transaction_date",
        "direction",
        "original_amount",
        "open_amount",
        "status",
        "description",
        "receipt_reference",
        "last_settlement_date",
        "total_settled_amount",
        "balance_direction",
        "employee_current_balance",
    }
