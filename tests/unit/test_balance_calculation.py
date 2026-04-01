from decimal import Decimal

from models.common import compute_balance_direction, quantize_money


def test_balance_direction_positive_means_company_owes_employee():
    assert compute_balance_direction(Decimal("15.00")).value == "company_owes_employee"


def test_balance_direction_negative_means_employee_owes_company():
    assert compute_balance_direction(Decimal("-15.00")).value == "employee_owes_company"


def test_balance_direction_zero_means_settled():
    assert compute_balance_direction(Decimal("0.00")).value == "settled"


def test_quantize_money_normalizes_to_two_decimals():
    assert quantize_money("10.235") == Decimal("10.24")
