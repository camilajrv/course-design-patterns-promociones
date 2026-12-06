from discounts.discount_strategy import DiscountStrategy
from utils.money_utils import to_decimal, round_money

class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("Discount percentage must be between 0 and 100")
        self.percentage = percentage

    def calculate_discount(self, price):
        discount = (
            to_decimal(price)
            * to_decimal(self.percentage)
            / to_decimal(100)
        )

        return float(round_money(discount))
