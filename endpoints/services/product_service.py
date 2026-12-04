import math


class ProductService:
    def __init__(self, product_repository, category_repository):
        self.product_repository = product_repository
        self.category_repository = category_repository

    def get_products(self, category=None):
        if category:
            return self.product_repository.get_by_category(category), 200

        return self.product_repository.get_all(), 200

    def get_product_by_id(self, product_id):
        product = self.product_repository.get_by_id(product_id)

        if product is None:
            return {"message": "Product not found"}, 404

        return product, 200

    def create_product(self, name, category, price):
        name = name.strip()
        category = category.strip()

        if not name:
            return {"message": "Product name is required"}, 400

        if not category:
            return {"message": "Product category is required"}, 400

        if not math.isfinite(price) or price <= 0:
            return {
                "message": "Product price must be greater than zero"
            }, 400

        categories = self.category_repository.get_all()
        existing_category = next(
            (
                item for item in categories
                if item["name"].lower() == category.lower()
            ),
            None
        )

        if existing_category is None:
            return {"message": "Category does not exist"}, 400

        category = existing_category["name"]

        products = self.product_repository.get_all()
        new_product = {
            "id": max(
                (product["id"] for product in products),
                default=0
            ) + 1,
            "name": name,
            "category": category,
            "price": price
        }

        self.product_repository.add(new_product)

        return {
            "message": "Product added successfully",
            "product": new_product
        }, 201
