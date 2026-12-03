from discounts.discount_strategy import DiscountStrategy


class NoDiscount(DiscountStrategy):
    def calculate_discount(self, price):
        return 0.0
