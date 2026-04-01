from repositories.employee_repository import EmployeeRepository
from repositories.settlement_repository import SettlementRepository
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.ledger_service import LedgerService
from services.settlement_service import SettlementService
from storage.database import init_database


def test_settlement_workflow_updates_remaining_balance():
    connection = init_database(":memory:")
    employee_repo = EmployeeRepository(connection)
    transaction_repo = TransactionRepository(connection)
    settlement_repo = SettlementRepository(connection)
    employee_service = EmployeeService(employee_repo)
    ledger_service = LedgerService(employee_repo, transaction_repo)
    settlement_service = SettlementService(transaction_repo, settlement_repo)

    employee_id = employee_service.create_employee("Ali Hassan")
    transaction_id = ledger_service.create_transaction(
        employee_id=employee_id,
        transaction_date="2026-04-01",
        amount="100.00",
        direction="payable_to_employee",
        description="Receipt reimbursement",
    )

    settlement_service.create_settlement(
        transaction_id=transaction_id,
        settlement_date="2026-04-02",
        amount="40.00",
        settlement_type="paid",
        description="Partial payment",
    )

    transaction = transaction_repo.get(transaction_id)
    ledger = ledger_service.get_employee_ledger(employee_id)

    assert transaction is not None
    assert transaction.open_amount == 60
    assert transaction.status.value == "partially_settled"
    assert ledger["employee"].current_balance == 60
