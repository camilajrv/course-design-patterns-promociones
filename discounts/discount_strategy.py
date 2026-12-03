from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    """Common contract for all discount calculation strategies."""

    @abstractmethod
    def calculate_discount(self, price):
        """Return the monetary discount for the supplied product price."""
        raise NotImplementedError
