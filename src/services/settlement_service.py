from __future__ import annotations

import uuid
from decimal import Decimal

from models.common import Direction, SettlementType, TransactionStatus, ValidationError, parse_date, require_positive_money
from repositories.settlement_repository import SettlementRepository
from repositories.transaction_repository import TransactionRepository


class SettlementService:
    def __init__(self, transaction_repository: TransactionRepository, settlement_repository: SettlementRepository) -> None:
        self.transaction_repository = transaction_repository
        self.settlement_repository = settlement_repository

    def create_settlement(
        self,
        transaction_id: str,
        settlement_date: str,
        amount: str | Decimal,
        settlement_type: str,
        description: str,
        receipt_reference: str = "",
    ) -> str:
        transaction = self.transaction_repository.get(transaction_id)
        if not transaction:
            raise ValidationError("Transaction was not found.")
        parsed_amount = require_positive_money(amount)
        if parsed_amount > transaction.open_amount:
            raise ValidationError("Settlement amount cannot exceed the remaining open amount.")
        parsed_type = SettlementType(settlement_type)
        if parsed_type == SettlementType.PAID and transaction.direction != Direction.PAYABLE_TO_EMPLOYEE:
            raise ValidationError("Paid settlements can only be used for amounts you owe the employee.")
        if parsed_type == SettlementType.RECEIVED and transaction.direction != Direction.RECEIVABLE_FROM_EMPLOYEE:
            raise ValidationError("Received settlements can only be used for amounts the employee owes you.")
        if parsed_type == SettlementType.RECEIPT_OFFSET and transaction.direction != Direction.RECEIVABLE_FROM_EMPLOYEE:
            raise ValidationError("Receipt offset can only be used when the employee owes you.")
        clean_description = description.strip()
        if not clean_description:
            raise ValidationError("Settlement description is required.")
        settlement_id = str(uuid.uuid4())
        self.settlement_repository.create(
            settlement_id=settlement_id,
            transaction_id=transaction_id,
            settlement_date=parse_date(settlement_date).isoformat(),
            settlement_type=parsed_type,
            amount=parsed_amount,
            description=clean_description,
            receipt_reference=receipt_reference.strip(),
        )
        new_open_amount = transaction.open_amount - parsed_amount
        new_status = (
            TransactionStatus.SETTLED
            if new_open_amount == Decimal("0.00")
            else TransactionStatus.PARTIALLY_SETTLED
        )
        self.transaction_repository.set_open_amount(transaction_id, new_open_amount, new_status)
        return settlement_id

    def list_settlements(self, transaction_id: str):
        return self.settlement_repository.list_by_transaction(transaction_id)
