import json


class DatabaseConnection:

    def __init__(self, json_file_path):
        self.json_file_path = json_file_path
        self.data = None

    def connect(self):
        try:
            with open(self.json_file_path, 'r', encoding='utf-8') as json_file:
                self.data = json.load(json_file)
        except FileNotFoundError as error:
            raise FileNotFoundError(
                f"JSON database file not found: {self.json_file_path}"
            ) from error

    def _save(self):
        if self.data is None:
            return

        with open(self.json_file_path, 'w', encoding='utf-8') as json_file:
            json.dump(self.data, json_file, indent=4)

    def get_products(self):
        if self.data:
            return self.data.get('products', [])
        return []

    def add_product(self, new_product):
        if self.data is not None:
            self.data.setdefault('products', []).append(new_product)
            self._save()

    def get_categories(self):
        if self.data:
            return self.data.get('categories', [])
        return []

    def add_category(self, new_category):
        if self.data is not None:
            self.data.setdefault('categories', []).append(new_category)
            self._save()

    def remove_category(self, category_name):
        if self.data is not None:
            categories = self.data.get('categories', [])

            self.data['categories'] = [
                category for category in categories
                if category['name'] != category_name
            ]

            self._save()

    def get_favorites(self):
        if self.data:
            return self.data.get('favorites', [])
        return []

    def add_favorite(self, new_favorite):
        if self.data is not None:
            self.data.setdefault('favorites', []).append(new_favorite)
            self._save()

    def remove_favorite(self, user_id, product_id):
        if self.data is not None:
            favorites = self.data.get('favorites', [])

            self.data['favorites'] = [
                favorite for favorite in favorites
                if not (
                    favorite['user_id'] == user_id
                    and favorite['product_id'] == product_id
                )
            ]

            self._save()


            

