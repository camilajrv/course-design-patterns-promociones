
import unittest

from decimal import Decimal

from discounts.percentage_discount import PercentageDiscount
from discounts.fixed_amount_discount import FixedAmountDiscount
from unittest.mock import Mock
from endpoints.services.promotion_service import PromotionService

class MonetaryPrecisionTests(unittest.TestCase):
    """Validate the proposed monetary rounding policy."""

    def test_pm01_percentage_discount_rounding(self):
        """PM01: 10% of 26.75 must round to 2.68."""
        strategy = PercentageDiscount(10)

        result = strategy.calculate_discount(26.75)

        self.assertEqual(
            Decimal(str(result)),
            Decimal("2.68")
        )

    def test_pm02_fixed_discount_rounding(self):
        """PM02: A fixed discount of 2.675 must round to 2.68."""
        strategy = FixedAmountDiscount(2.675)

        result = strategy.calculate_discount(100)

        self.assertEqual(
            Decimal(str(result)),
            Decimal("2.68")
        )

    def test_pm03_percentage_discount_half_cent(self):
        """PM03: 10% of 10.05 must round to 1.01."""
        strategy = PercentageDiscount(10)

        result = strategy.calculate_discount(10.05)

        self.assertEqual(
            Decimal(str(result)),
            Decimal("1.01")
        )

    def test_pm04_fixed_discount_control(self):
        """PM04: A fixed discount of 15 must remain unchanged."""
        strategy = FixedAmountDiscount(15)

        result = strategy.calculate_discount(100)

        self.assertEqual(
            Decimal(str(result)),
            Decimal("15.00")
        )

    def test_pm05_final_price_integration(self):
        """PM05: Validate discount and final price integration."""

        repository = Mock()

        repository.get_by_id.return_value = {
            "id": 1,
            "price": 26.75
        }

        service = PromotionService(repository)

        result, status = service.calculate_product_discount(
            1,
            "percentage",
            10
        )

        self.assertEqual(status, 200)

        self.assertEqual(
            Decimal(str(result["original_price"])),
            Decimal("26.75")
        )

        self.assertEqual(
            Decimal(str(result["discount_applied"])),
            Decimal("2.68")
        )

        self.assertEqual(
            Decimal(str(result["final_price"])),
            Decimal("24.07")
        )

if __name__ == "__main__":
    unittest.main()
