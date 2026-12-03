from utils.database_connection import DatabaseConnection


class ProductRepository:
    def __init__(self, database=None):
        self.db = database or DatabaseConnection("db.json")
        if database is None:
            self.db.connect()

    def get_all(self):
        return self.db.get_products()

    def get_by_id(self, product_id):
        return next(
            (
                product for product in self.get_all()
                if product["id"] == product_id
            ),
            None
        )

    def get_by_category(self, category_name):
        return [
            product for product in self.get_all()
            if product["category"].lower() == category_name.lower()
        ]

    def add(self, new_product):
        self.db.add_product(new_product)
