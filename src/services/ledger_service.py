from __future__ import annotations

import uuid
from decimal import Decimal

from models.common import Direction, ValidationError, parse_date, quantize_money, require_positive_money
from repositories.employee_repository import EmployeeRepository
from repositories.transaction_repository import TransactionRepository


class LedgerService:
    def __init__(self, employee_repository: EmployeeRepository, transaction_repository: TransactionRepository) -> None:
        self.employee_repository = employee_repository
        self.transaction_repository = transaction_repository

    def create_transaction(
        self,
        employee_id: str,
        transaction_date: str,
        amount: str | Decimal,
        direction: str,
        description: str,
        receipt_reference: str = "",
    ) -> str:
        if not self.employee_repository.get(employee_id):
            raise ValidationError("Employee account was not found.")
        clean_description = description.strip()
        if not clean_description:
            raise ValidationError("Description is required.")
        transaction_id = str(uuid.uuid4())
        self.transaction_repository.create(
            transaction_id=transaction_id,
            employee_id=employee_id,
            transaction_date=parse_date(transaction_date).isoformat(),
            direction=Direction(direction),
            amount=require_positive_money(amount),
            description=clean_description,
            receipt_reference=receipt_reference.strip(),
        )
        return transaction_id

    def edit_transaction(
        self,
        transaction_id: str,
        transaction_date: str,
        amount: str | Decimal,
        direction: str,
        description: str,
        receipt_reference: str,
        correction_note: str,
    ) -> None:
        transaction = self.transaction_repository.get(transaction_id)
        if not transaction:
            raise ValidationError("Transaction was not found.")
        clean_note = correction_note.strip()
        if not clean_note:
            raise ValidationError("Correction note is required when editing a transaction.")
        settlements_exist = transaction.amount != transaction.open_amount
        if settlements_exist:
            if (
                transaction.transaction_date != parse_date(transaction_date).isoformat()
                or quantize_money(amount) != transaction.amount
                or direction != transaction.direction.value
            ):
                raise ValidationError("Date, amount, and direction cannot be edited after settlements exist.")
            self.transaction_repository.update_post_settlement(
                transaction_id,
                description.strip(),
                receipt_reference.strip(),
                clean_note,
            )
            return
        self.transaction_repository.update(
            transaction_id=transaction_id,
            transaction_date=parse_date(transaction_date).isoformat(),
            amount=require_positive_money(amount),
            direction=Direction(direction),
            description=description.strip(),
            receipt_reference=receipt_reference.strip(),
            correction_note=clean_note,
        )

    def get_employee_ledger(self, employee_id: str) -> dict:
        employee = self.employee_repository.get(employee_id)
        if not employee:
            raise ValidationError("Employee account was not found.")
        return {"employee": employee, "transactions": self.transaction_repository.list_by_employee(employee_id)}

    def filter_transactions(
        self,
        employee_id: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        direction: str | None = None,
        status: str | None = None,
        include_archived: bool = False,
    ) -> list[dict]:
        normalized_from = parse_date(date_from).isoformat() if date_from else None
        normalized_to = parse_date(date_to).isoformat() if date_to else None
        return self.transaction_repository.list_filtered(
            employee_id=employee_id or None,
            date_from=normalized_from,
            date_to=normalized_to,
            direction=direction or None,
            status=status or None,
            include_archived=include_archived,
        )
