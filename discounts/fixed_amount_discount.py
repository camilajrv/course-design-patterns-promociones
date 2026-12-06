from discounts.discount_strategy import DiscountStrategy
from utils.money_utils import round_money

class FixedAmountDiscount(DiscountStrategy):
    def __init__(self, amount):
        if amount < 0:
            raise ValueError("Fixed discount amount cannot be negative")
        self.amount = amount

    def calculate_discount(self, price):
        if self.amount > price:
            raise ValueError("Discount cannot exceed product price")
        return float(round_money(self.amount))
