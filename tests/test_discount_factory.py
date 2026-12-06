import unittest

from discounts.discount_factory import DiscountFactory, UnknownDiscountTypeError
from discounts.fixed_amount_discount import FixedAmountDiscount
from discounts.no_discount import NoDiscount
from discounts.percentage_discount import PercentageDiscount


class DiscountFactoryTests(unittest.TestCase):
    def test_creates_percentage_discount(self):
        self.assertIsInstance(DiscountFactory.create("percentage", 20), PercentageDiscount)

    def test_creates_fixed_discount(self):
        self.assertIsInstance(DiscountFactory.create("fixed", 15), FixedAmountDiscount)

    def test_creates_no_discount_without_value(self):
        self.assertIsInstance(DiscountFactory.create("none"), NoDiscount)

    def test_rejects_unknown_type(self):
        with self.assertRaises(UnknownDiscountTypeError):
            DiscountFactory.create("seasonal", 10)

    def test_rejects_missing_value(self):
        with self.assertRaises(ValueError):
            DiscountFactory.create("percentage")

    def test_rejects_non_finite_value(self):
        with self.assertRaises(ValueError):
            DiscountFactory.create("fixed", float("nan"))