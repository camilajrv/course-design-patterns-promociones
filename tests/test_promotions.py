import importlib.util
import json
import os
import tempfile
import unittest

from discounts.discount_calculator import DiscountCalculator
from discounts.fixed_amount_discount import FixedAmountDiscount
from discounts.no_discount import NoDiscount
from discounts.percentage_discount import PercentageDiscount
from dependencies import build_dependencies


class DiscountStrategyTests(unittest.TestCase):
    def test_percentage_discount(self):
        strategy = PercentageDiscount(20)
        self.assertEqual(strategy.calculate_discount(100), 20)

    def test_fixed_amount_discount(self):
        strategy = FixedAmountDiscount(15)
        self.assertEqual(strategy.calculate_discount(100), 15)

    def test_no_discount(self):
        self.assertEqual(NoDiscount().calculate_discount(100), 0.0)

    def test_percentage_discount_rejects_values_over_100(self):
        with self.assertRaises(ValueError):
            PercentageDiscount(101)

    def test_fixed_discount_cannot_exceed_price(self):
        with self.assertRaises(ValueError):
            FixedAmountDiscount(101).calculate_discount(100)

    def test_calculator_can_change_strategy(self):
        calculator = DiscountCalculator(PercentageDiscount(10))
        self.assertEqual(calculator.calculate(100), 10)
        calculator.set_strategy(FixedAmountDiscount(25))
        self.assertEqual(calculator.calculate(100), 25)


class PromotionServiceTests(unittest.TestCase):
    def setUp(self):
        self.original_directory = os.getcwd()
        self.temp_directory = tempfile.TemporaryDirectory()
        os.chdir(self.temp_directory.name)

        with open("db.json", "w", encoding="utf-8") as data_file:
            json.dump(
                {
                    "products": [
                        {"id": 1, "name": "T-Shirt", "category": "men", "price": 100.0}
                    ],
                    "categories": [{"id": 1, "name": "men"}],
                    "favorites": []
                },
                data_file
            )

        self.services = build_dependencies()
        self.service = self.services["promotion_service"]

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temp_directory.cleanup()

    def test_calculate_percentage_discount(self):
        result, status = self.service.calculate_product_discount(1, "percentage", 20)
        self.assertEqual(status, 200)
        self.assertEqual(result["original_price"], 100.0)
        self.assertEqual(result["discount_applied"], 20.0)
        self.assertEqual(result["final_price"], 80.0)

    def test_calculate_fixed_discount(self):
        result, status = self.service.calculate_product_discount(1, "fixed", 15)
        self.assertEqual(status, 200)
        self.assertEqual(result["discount_applied"], 15.0)
        self.assertEqual(result["final_price"], 85.0)

    def test_calculate_without_discount(self):
        result, status = self.service.calculate_product_discount(1, "none")
        self.assertEqual(status, 200)
        self.assertEqual(result["discount_applied"], 0.0)
        self.assertEqual(result["final_price"], 100.0)

    def test_product_is_not_modified(self):
        self.service.calculate_product_discount(1, "percentage", 20)
        product = self.services["product_service"].get_product_by_id(1)[0]
        self.assertEqual(product["price"], 100.0)

    def test_product_not_found(self):
        result, status = self.service.calculate_product_discount(999, "percentage", 20)
        self.assertEqual(status, 404)
        self.assertEqual(result["message"], "Product not found")

    def test_reject_percentage_over_100(self):
        result, status = self.service.calculate_product_discount(1, "percentage", 120)
        self.assertEqual(status, 400)

    def test_reject_fixed_discount_over_price(self):
        result, status = self.service.calculate_product_discount(1, "fixed", 120)
        self.assertEqual(status, 400)

    def test_reject_negative_discount(self):
        result, status = self.service.calculate_product_discount(1, "fixed", -5)
        self.assertEqual(status, 400)

    def test_reject_unknown_discount_type(self):
        result, status = self.service.calculate_product_discount(1, "seasonal", 10)
        self.assertEqual(status, 400)


@unittest.skipUnless(importlib.util.find_spec("flask") and importlib.util.find_spec("flask_restful"), "Flask dependencies are not installed")
class PromotionEndpointTests(unittest.TestCase):
    def setUp(self):
        self.original_directory = os.getcwd()
        self.temp_directory = tempfile.TemporaryDirectory()
        os.chdir(self.temp_directory.name)
        with open("db.json", "w", encoding="utf-8") as data_file:
            json.dump(
                {
                    "products": [{"id": 1, "name": "T-Shirt", "category": "men", "price": 100.0}],
                    "categories": [{"id": 1, "name": "men"}],
                    "favorites": []
                },
                data_file
            )
        from app import create_app
        self.client = create_app().test_client()

    def tearDown(self):
        os.chdir(self.original_directory)
        self.temp_directory.cleanup()

    def test_endpoint_calculates_discount_with_authentication(self):
        response = self.client.post(
            "/promotions/products/1/calculate",
            headers={"Authorization": "abcd1234"},
            json={"discount_type": "percentage", "value": 20}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["final_price"], 80.0)

    def test_endpoint_rejects_request_without_token(self):
        response = self.client.post(
            "/promotions/products/1/calculate",
            json={"discount_type": "percentage", "value": 20}
        )
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
