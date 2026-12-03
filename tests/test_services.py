import json
import os
import tempfile
import unittest

from dependencies import build_dependencies


class ServiceLayerTests(unittest.TestCase):
    def setUp(self):
        self.original_directory = os.getcwd()
        self.temp_directory = tempfile.TemporaryDirectory()
        os.chdir(self.temp_directory.name)

        with open("db.json", "w", encoding="utf-8") as data_file:
            json.dump(
                {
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
                },
                data_file
            )

        self.services = build_dependencies()

    def tearDown(self):
        os.chdir(self.original_directory)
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


if __name__ == "__main__":
    unittest.main()
