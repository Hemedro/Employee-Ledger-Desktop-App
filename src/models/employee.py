from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from models.common import BalanceDirection


@dataclass(slots=True)
class Employee:
    id: str
    full_name: str
    code: str
    notes: str
    is_archived: bool
    current_balance: Decimal
    balance_direction: BalanceDirection
    created_at: str
    updated_at: str
