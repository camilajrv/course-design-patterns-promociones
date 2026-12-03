from discounts.discount_strategy import DiscountStrategy


class DiscountCalculator:
    """Context that delegates discount calculations to a strategy."""

    def __init__(self, strategy):
        self.set_strategy(strategy)

    def set_strategy(self, strategy):
        if not isinstance(strategy, DiscountStrategy):
            raise TypeError("strategy must implement DiscountStrategy")
        self.strategy = strategy

    def calculate(self, price):
        if price < 0:
            raise ValueError("Product price cannot be negative")
        return self.strategy.calculate_discount(price)
