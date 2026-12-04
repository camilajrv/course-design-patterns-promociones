import importlib.util
import json
import os
import tempfile
import unittest

from dependencies import build_dependencies
from utils.database_connection import DatabaseConnection

TEST_DATA = {
    "products": [
        {
            "id": 1,
            "name": "T-Shirt",
            "category": "men",
            "price": 20.99
        }
    ],
    "categories": [{"id": 1, "name": "men"}],
    "favorites": []
}


class ServiceLayerTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.database_path = os.path.join(self.temp_directory.name, "db.json")

        with open(self.database_path, "w", encoding="utf-8") as data_file:
            json.dump(TEST_DATA, data_file)

        self.services = build_dependencies(self.database_path)

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_create_and_retrieve_product(self):
        result, status = self.services["product_service"].create_product(
            "Jacket", "men", 30.0
        )

        self.assertEqual(status, 201)
        product_id = result["product"]["id"]

        retrieved, status = self.services["product_service"].get_product_by_id(
            product_id
        )
        self.assertEqual(status, 200)
        self.assertEqual(retrieved["name"], "Jacket")

    def test_reject_product_with_invalid_price(self):
        result, status = self.services["product_service"].create_product(
            "Jacket", "men", 0
        )

        self.assertEqual(status, 400)
        self.assertEqual(
            result["message"],
            "Product price must be greater than zero"
        )

    def test_reject_product_with_non_finite_price(self):
        for price in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(price=price):
                result, status = self.services["product_service"].create_product(
                    "Jacket", "men", price
                )

                self.assertEqual(status, 400)
                self.assertEqual(
                    result["message"],
                    "Product price must be greater than zero"
                )

    def test_product_uses_existing_category_name(self):
        result, status = self.services["product_service"].create_product(
            "Jacket", "  MEN ", 30.0
        )

        self.assertEqual(status, 201)
        self.assertEqual(result["product"]["category"], "men")

    def test_reject_duplicate_category(self):
        result, status = self.services["category_service"].create_category(
            "MEN"
        )

        self.assertEqual(status, 400)
        self.assertEqual(result["message"], "Category already exists")

    def test_shared_database_preserves_all_entity_updates(self):
        category_result, category_status = (
            self.services["category_service"].create_category("kids")
        )
        product_result, product_status = (
            self.services["product_service"].create_product(
                "Cap", "kids", 12.0
            )
        )
        favorite_result, favorite_status = (
            self.services["favorite_service"].add_favorite(
                7, product_result["product"]["id"]
            )
        )

        self.assertEqual(category_status, 201)
        self.assertEqual(product_status, 201)
        self.assertEqual(favorite_status, 201)

        self.assertIn(
            "kids",
            [
                category["name"]
                for category in self.services["category_service"].get_categories()[0]
            ]
        )
        self.assertTrue(
            any(
                product["name"] == "Cap"
                for product in self.services["product_service"].get_products()[0]
            )
        )
        self.assertEqual(
            len(self.services["favorite_service"].get_favorites()[0]), 1
        )


class DatabaseConnectionTests(unittest.TestCase):
    def test_missing_file_raises_error(self):
        with tempfile.TemporaryDirectory() as temp_directory:
            database = DatabaseConnection(
                os.path.join(temp_directory, "missing.json")
            )

            with self.assertRaises(FileNotFoundError):
                database.connect()


@unittest.skipUnless(
    importlib.util.find_spec("flask")
    and importlib.util.find_spec("flask_restful"),
    "Flask dependencies are not installed"
)
class ProductEndpointTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        database_path = os.path.join(self.temp_directory.name, "db.json")

        with open(database_path, "w", encoding="utf-8") as data_file:
            json.dump(TEST_DATA, data_file)

        from app import create_app
        self.client = create_app(database_path).test_client()
        self.headers = {"Authorization": "abcd1234"}

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_product_id_takes_precedence_over_category_filter(self):
        response = self.client.get(
            "/products/1?category=women",
            headers=self.headers
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["id"], 1)

    def test_endpoint_rejects_nan_price(self):
        response = self.client.post(
            "/products",
            headers=self.headers,
            json={"name": "Cap", "category": "men", "price": "nan"}
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
