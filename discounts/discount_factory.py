import math

from discounts.fixed_amount_discount import FixedAmountDiscount
from discounts.no_discount import NoDiscount
from discounts.percentage_discount import PercentageDiscount


class UnknownDiscountTypeError(Exception):
    """Raised when the requested discount type is not registered."""


class DiscountFactory:
    """Create the discount strategy that matches a discount type."""

    _strategies_with_value = {
        "percentage": PercentageDiscount,
        "fixed": FixedAmountDiscount,
    }

    @classmethod
    def create(cls, discount_type, value=None):
        if discount_type == "none":
            return NoDiscount()

        strategy_class = cls._strategies_with_value.get(discount_type)
        if strategy_class is None:
            raise UnknownDiscountTypeError(discount_type)

        return strategy_class(cls._parse_value(value))

    @staticmethod
    def _parse_value(value):
        if value is None:
            raise ValueError("Discount value is required")
        parsed_value = float(value)
        if not math.isfinite(parsed_value):
            raise ValueError("Discount value must be finite")
        return parsed_value