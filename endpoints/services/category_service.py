class CategoryService:
    def __init__(self, category_repository):
        self.category_repository = category_repository

    def get_categories(self):
        return self.category_repository.get_all(), 200

    def get_category_by_id(self, category_id):
        category = self.category_repository.get_by_id(category_id)

        if category is None:
            return {"message": "Category not found"}, 404

        return category, 200

    def create_category(self, name):
        name = name.strip()

        if not name:
            return {"message": "Category name is required"}, 400

        categories = self.category_repository.get_all()
        category_exists = any(
            category["name"].lower() == name.lower()
            for category in categories
        )

        if category_exists:
            return {"message": "Category already exists"}, 400

        new_category = {
            "id": max(
                (category["id"] for category in categories),
                default=0
            ) + 1,
            "name": name
        }

        self.category_repository.add(new_category)

        return {
            "message": "Category added successfully",
            "category": new_category
        }, 201

    def remove_category(self, name):
        name = name.strip()

        if not name:
            return {"message": "Category name is required"}, 400

        categories = self.category_repository.get_all()
        category = next(
            (
                item for item in categories
                if item["name"].lower() == name.lower()
            ),
            None
        )

        if category is None:
            return {"message": "Category not found"}, 404

        self.category_repository.remove(category["name"])

        return {"message": "Category removed successfully"}, 200
