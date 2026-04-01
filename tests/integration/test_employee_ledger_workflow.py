from repositories.employee_repository import EmployeeRepository
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.ledger_service import LedgerService
from storage.database import init_database


def test_employee_ledger_workflow():
    connection = init_database(":memory:")
    employee_repo = EmployeeRepository(connection)
    transaction_repo = TransactionRepository(connection)
    employee_service = EmployeeService(employee_repo)
    ledger_service = LedgerService(employee_repo, transaction_repo)

    first_employee = employee_service.create_employee("Ali Hassan", "A01", "Medical")
    second_employee = employee_service.create_employee("Sara Ahmed", "S02", "Advance")

    ledger_service.create_transaction(
        employee_id=first_employee,
        transaction_date="2026-04-01",
        amount="150.00",
        direction="payable_to_employee",
        description="Medical reimbursement",
    )
    ledger_service.create_transaction(
        employee_id=second_employee,
        transaction_date="2026-04-02",
        amount="200.00",
        direction="receivable_from_employee",
        description="Cash advance",
    )

    ali_ledger = ledger_service.get_employee_ledger(first_employee)
    sara_ledger = ledger_service.get_employee_ledger(second_employee)

    assert ali_ledger["employee"].full_name == "Ali Hassan"
    assert len(ali_ledger["transactions"]) == 1
    assert ali_ledger["employee"].current_balance == 150
    assert sara_ledger["employee"].balance_direction.value == "employee_owes_company"
