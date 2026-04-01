from __future__ import annotations

from services.employee_service import EmployeeService
from services.ledger_service import LedgerService


class DemoDataService:
    def __init__(self, employee_service: EmployeeService, ledger_service: LedgerService) -> None:
        self.employee_service = employee_service
        self.ledger_service = ledger_service

    def load_demo_data(self) -> None:
        if self.employee_service.list_employees(include_archived=True):
            return
        ali = self.employee_service.create_employee("Ali Hassan", "A01", "Medical staff")
        sara = self.employee_service.create_employee("Sara Ahmed", "S02", "Advance tracking")
        self.ledger_service.create_transaction(
            employee_id=ali,
            transaction_date="2026-04-01",
            amount="150.00",
            direction="payable_to_employee",
            description="Medical receipt reimbursement",
            receipt_reference="MED-001",
        )
        self.ledger_service.create_transaction(
            employee_id=sara,
            transaction_date="2026-04-02",
            amount="200.00",
            direction="receivable_from_employee",
            description="Cash advance issued",
            receipt_reference="ADV-002",
        )
