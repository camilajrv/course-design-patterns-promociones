from discounts.discount_strategy import DiscountStrategy


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage):
        if not 0 <= percentage <= 100:
            raise ValueError("Discount percentage must be between 0 and 100")
        self.percentage = percentage

    def calculate_discount(self, price):
        return round(price * self.percentage / 100, 2)
