from __future__ import annotations

import csv
from pathlib import Path

from models.common import BalanceDirection
from repositories.employee_repository import EmployeeRepository
from services.ledger_service import LedgerService


class ExportService:
    def __init__(self, ledger_service: LedgerService, employee_repository: EmployeeRepository) -> None:
        self.ledger_service = ledger_service
        self.employee_repository = employee_repository

    def export_transactions(
        self,
        output_path: str,
        employee_id: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        direction: str | None = None,
        status: str | None = None,
        include_archived: bool = False,
    ) -> Path:
        rows = self.ledger_service.filter_transactions(
            employee_id=employee_id,
            date_from=date_from,
            date_to=date_to,
            direction=direction,
            status=status,
            include_archived=include_archived,
        )
        employees = {employee.id: employee for employee in self.employee_repository.list(include_archived=True)}
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=[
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
                ],
            )
            writer.writeheader()
            for row in rows:
                employee = employees.get(row["employee_id"])
                writer.writerow(
                    {
                        "employee_name": row["full_name"],
                        "transaction_id": row["id"],
                        "transaction_date": row["transaction_date"],
                        "direction": row["direction"],
                        "original_amount": f"{float(row['amount']):.2f}",
                        "open_amount": f"{float(row['open_amount']):.2f}",
                        "status": row["status"],
                        "description": row["description"],
                        "receipt_reference": row["receipt_reference"],
                        "last_settlement_date": row["last_settlement_date"] or "",
                        "total_settled_amount": f"{float(row['total_settled_amount']):.2f}",
                        "balance_direction": employee.balance_direction.value if employee else BalanceDirection.SETTLED.value,
                        "employee_current_balance": f"{float(employee.current_balance):.2f}" if employee else "0.00",
                    }
                )
        return path
