
from decimal import Decimal, ROUND_HALF_UP


MONEY_PRECISION = Decimal("0.01")


def to_decimal(value):
    """Convert a numeric value to Decimal."""
    return Decimal(str(value))


def round_money(value):
    """Round a monetary value to two decimal places."""
    return to_decimal(value).quantize(
        MONEY_PRECISION,
        rounding=ROUND_HALF_UP
    )
