from repositories.employee_repository import EmployeeRepository
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.ledger_service import LedgerService
from storage.database import init_database


def test_filter_transactions_by_status_and_direction():
    connection = init_database(":memory:")
    employee_repo = EmployeeRepository(connection)
    transaction_repo = TransactionRepository(connection)
    employee_service = EmployeeService(employee_repo)
    ledger_service = LedgerService(employee_repo, transaction_repo)

    employee_id = employee_service.create_employee("Sara Ahmed")
    ledger_service.create_transaction(
        employee_id=employee_id,
        transaction_date="2026-04-01",
        amount="50.00",
        direction="payable_to_employee",
        description="Medical",
    )
    ledger_service.create_transaction(
        employee_id=employee_id,
        transaction_date="2026-04-03",
        amount="75.00",
        direction="receivable_from_employee",
        description="Advance",
    )

    filtered = ledger_service.filter_transactions(
        employee_id=employee_id,
        direction="receivable_from_employee",
        status="open",
    )

    assert len(filtered) == 1
    assert filtered[0]["direction"] == "receivable_from_employee"
