import pytest

from repositories.employee_repository import EmployeeRepository
from repositories.settlement_repository import SettlementRepository
from repositories.transaction_repository import TransactionRepository
from services.employee_service import EmployeeService
from services.ledger_service import LedgerService
from services.settlement_service import SettlementService
from storage.database import init_database


def build_services():
    connection = init_database(":memory:")
    employee_repo = EmployeeRepository(connection)
    transaction_repo = TransactionRepository(connection)
    settlement_repo = SettlementRepository(connection)
    employee_service = EmployeeService(employee_repo)
    ledger_service = LedgerService(employee_repo, transaction_repo)
    settlement_service = SettlementService(transaction_repo, settlement_repo)
    return employee_service, ledger_service, settlement_service, transaction_repo


def test_settlement_cannot_exceed_open_amount():
    employee_service, ledger_service, settlement_service, _ = build_services()
    employee_id = employee_service.create_employee("Ali Hassan")
    transaction_id = ledger_service.create_transaction(
        employee_id=employee_id,
        transaction_date="2026-04-01",
        amount="100.00",
        direction="payable_to_employee",
        description="Receipt reimbursement",
    )

    with pytest.raises(Exception) as exc:
        settlement_service.create_settlement(
            transaction_id=transaction_id,
            settlement_date="2026-04-02",
            amount="150.00",
            settlement_type="paid",
            description="Overpayment",
        )

    assert "cannot exceed" in str(exc.value)


def test_full_settlement_marks_transaction_settled():
    employee_service, ledger_service, settlement_service, transaction_repo = build_services()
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
        amount="100.00",
        settlement_type="paid",
        description="Paid in full",
    )

    transaction = transaction_repo.get(transaction_id)
    assert transaction is not None
    assert transaction.open_amount == 0
    assert transaction.status.value == "settled"
