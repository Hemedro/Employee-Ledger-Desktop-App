from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from enum import Enum

TWOPLACES = Decimal("0.01")


class LedgerError(Exception):
    """Base application error."""


class ValidationError(LedgerError):
    """Validation error shown to the user."""


class Direction(str, Enum):
    PAYABLE_TO_EMPLOYEE = "payable_to_employee"
    RECEIVABLE_FROM_EMPLOYEE = "receivable_from_employee"


class TransactionStatus(str, Enum):
    OPEN = "open"
    PARTIALLY_SETTLED = "partially_settled"
    SETTLED = "settled"


class SettlementType(str, Enum):
    PAID = "paid"
    RECEIVED = "received"
    RECEIPT_OFFSET = "receipt_offset"


class BalanceDirection(str, Enum):
    COMPANY_OWES_EMPLOYEE = "company_owes_employee"
    EMPLOYEE_OWES_COMPANY = "employee_owes_company"
    SETTLED = "settled"


def quantize_money(value: Decimal | str | int | float) -> Decimal:
    try:
        amount = value if isinstance(value, Decimal) else Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValidationError("Amount must be a valid number.") from exc
    return amount.quantize(TWOPLACES, rounding=ROUND_HALF_UP)


def require_positive_money(value: Decimal | str | int | float) -> Decimal:
    amount = quantize_money(value)
    if amount <= Decimal("0.00"):
        raise ValidationError("Amount must be greater than zero.")
    return amount


def parse_date(value: str | date) -> date:
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValidationError("Date must use YYYY-MM-DD format.") from exc


def now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


@dataclass(slots=True)
class MoneySummary:
    net_balance: Decimal
    balance_direction: BalanceDirection


def compute_balance_direction(net_balance: Decimal) -> BalanceDirection:
    if net_balance > Decimal("0.00"):
        return BalanceDirection.COMPANY_OWES_EMPLOYEE
    if net_balance < Decimal("0.00"):
        return BalanceDirection.EMPLOYEE_OWES_COMPANY
    return BalanceDirection.SETTLED
