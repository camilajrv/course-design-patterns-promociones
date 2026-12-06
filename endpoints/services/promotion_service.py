
import math

from discounts.discount_calculator import DiscountCalculator
from discounts.discount_factory import DiscountFactory, UnknownDiscountTypeError
from utils.money_utils import round_money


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
            strategy = DiscountFactory.create(normalized_type, value)
        except UnknownDiscountTypeError:
            return {
                "message": "Invalid discount type. Use percentage, fixed or none"
            }, 400
        except (TypeError, ValueError):
            return {"message": "A valid discount value is required"}, 400

        # Create a calculator per request so concurrent requests do not share
        # mutable strategy state.
        calculator = self.discount_calculator_factory(strategy)

        try:
            discount = calculator.calculate(price)
        except ValueError as error:
            return {"message": str(error)}, 400

        # Apply a consistent monetary rounding policy.
        original_price = round_money(price)
        discount_applied = round_money(discount)

        final_price = round_money(
            original_price - discount_applied
        )

        return {
            "product_id": product_id,
            "original_price": float(original_price),
            "discount_type": normalized_type,
            "discount_applied": float(discount_applied),
            "final_price": float(final_price)
        }, 200
