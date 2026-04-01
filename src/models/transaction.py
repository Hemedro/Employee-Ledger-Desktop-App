from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from models.common import Direction, TransactionStatus


@dataclass(slots=True)
class Transaction:
    id: str
    employee_id: str
    transaction_date: str
    direction: Direction
    amount: Decimal
    description: str
    receipt_reference: str
    status: TransactionStatus
    open_amount: Decimal
    correction_note: str
    created_at: str
    updated_at: str
