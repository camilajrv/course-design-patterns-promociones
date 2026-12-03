from utils.database_connection import DatabaseConnection


class CategoryRepository:
    def __init__(self, database=None):
        self.db = database or DatabaseConnection("db.json")
        if database is None:
            self.db.connect()

    def get_all(self):
        return self.db.get_categories()

    def get_by_id(self, category_id):
        return next(
            (
                category for category in self.get_all()
                if category["id"] == category_id
            ),
            None
        )

    def add(self, new_category):
        self.db.add_category(new_category)

    def remove(self, category_name):
        self.db.remove_category(category_name)
