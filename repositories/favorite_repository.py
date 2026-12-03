from utils.database_connection import DatabaseConnection


class FavoriteRepository:
    def __init__(self, database=None):
        self.db = database or DatabaseConnection("db.json")
        if database is None:
            self.db.connect()

    def get_all(self):
        return self.db.get_favorites()

    def add(self, new_favorite):
        self.db.add_favorite(new_favorite)

    def remove(self, user_id, product_id):
        self.db.remove_favorite(user_id, product_id)
