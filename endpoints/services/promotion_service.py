import math

from discounts.discount_calculator import DiscountCalculator
from discounts.fixed_amount_discount import FixedAmountDiscount
from discounts.no_discount import NoDiscount
from discounts.percentage_discount import PercentageDiscount


class PromotionService:
    """Coordinate product lookup, discount validation and price calculation."""

    def __init__(self, product_repository, discount_calculator_factory=DiscountCalculator):
        self.product_repository = product_repository
        self.discount_calculator_factory = discount_calculator_factory

    def calculate_product_discount(self, product_id, discount_type, value=None):
        product = self.product_repository.get_by_id(product_id)

        if product is None:
            return {"message": "Product not found"}, 404

        try:
            price = float(product["price"])
        except (KeyError, TypeError, ValueError):
            return {"message": "Product has an invalid price"}, 400

        if not math.isfinite(price) or price < 0:
            return {"message": "Product has an invalid price"}, 400

        normalized_type = (discount_type or "").strip().lower()

        try:
            if normalized_type == "percentage":
                discount_value = self._parse_value(value)
                strategy = PercentageDiscount(discount_value)
            elif normalized_type == "fixed":
                discount_value = self._parse_value(value)
                strategy = FixedAmountDiscount(discount_value)
                if discount_value > price:
                    return {
                        "message": "Discount cannot exceed product price"
                    }, 400
            elif normalized_type == "none":
                strategy = NoDiscount()
            else:
                return {
                    "message": "Invalid discount type. Use percentage, fixed or none"
                }, 400
        except (TypeError, ValueError):
            return {"message": "A valid discount value is required"}, 400

        # Create a calculator per request so concurrent requests do not share
        # mutable strategy state.
        calculator = self.discount_calculator_factory(strategy)
        discount = calculator.calculate(price)
        final_price = round(price - discount, 2)

        return {
            "product_id": product_id,
            "original_price": round(price, 2),
            "discount_type": normalized_type,
            "discount_applied": round(discount, 2),
            "final_price": final_price
        }, 200

    @staticmethod
    def _parse_value(value):
        if value is None:
            raise ValueError("Discount value is required")
        parsed_value = float(value)
        if not math.isfinite(parsed_value):
            raise ValueError("Discount value must be finite")
        return parsed_value
