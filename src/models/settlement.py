from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from models.common import SettlementType


@dataclass(slots=True)
class Settlement:
    id: str
    transaction_id: str
    settlement_date: str
    settlement_type: SettlementType
    amount: Decimal
    description: str
    receipt_reference: str
    created_at: str
