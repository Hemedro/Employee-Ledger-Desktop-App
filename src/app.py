from __future__ import annotations

from repositories.employee_repository import EmployeeRepository
from repositories.settlement_repository import SettlementRepository
from repositories.transaction_repository import TransactionRepository
from services.demo_data_service import DemoDataService
from services.employee_service import EmployeeService
from services.export_service import ExportService
from services.ledger_service import LedgerService
from services.settlement_service import SettlementService
from storage.database import init_database
from ui.main_window import MainWindow


def main() -> None:
    connection = init_database()
    employee_repository = EmployeeRepository(connection)
    transaction_repository = TransactionRepository(connection)
    settlement_repository = SettlementRepository(connection)

    employee_service = EmployeeService(employee_repository)
    ledger_service = LedgerService(employee_repository, transaction_repository)
    settlement_service = SettlementService(transaction_repository, settlement_repository)
    export_service = ExportService(ledger_service, employee_repository)
    DemoDataService(employee_service, ledger_service).load_demo_data()

    app = MainWindow(
        employee_service=employee_service,
        ledger_service=ledger_service,
        settlement_service=settlement_service,
        export_service=export_service,
        transaction_repository=transaction_repository,
    )
    app.mainloop()


if __name__ == "__main__":
    main()
