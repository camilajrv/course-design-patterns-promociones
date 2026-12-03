class FavoriteService:
    def __init__(self, favorite_repository, product_repository):
        self.favorite_repository = favorite_repository
        self.product_repository = product_repository

    def get_favorites(self):
        return self.favorite_repository.get_all(), 200

    def add_favorite(self, user_id, product_id):
        if user_id <= 0 or product_id <= 0:
            return {"message": "IDs must be greater than zero"}, 400

        product = self.product_repository.get_by_id(product_id)
        if product is None:
            return {"message": "Product not found"}, 404

        favorites = self.favorite_repository.get_all()
        favorite_exists = any(
            favorite["user_id"] == user_id
            and favorite["product_id"] == product_id
            for favorite in favorites
        )

        if favorite_exists:
            return {"message": "Product is already in favorites"}, 400

        new_favorite = {
            "user_id": user_id,
            "product_id": product_id
        }
        self.favorite_repository.add(new_favorite)

        return {
            "message": "Product added to favorites",
            "favorite": new_favorite
        }, 201

    def remove_favorite(self, user_id, product_id):
        if user_id <= 0 or product_id <= 0:
            return {"message": "IDs must be greater than zero"}, 400

        favorites = self.favorite_repository.get_all()
        favorite_exists = any(
            favorite["user_id"] == user_id
            and favorite["product_id"] == product_id
            for favorite in favorites
        )

        if not favorite_exists:
            return {"message": "Favorite not found"}, 404

        self.favorite_repository.remove(user_id, product_id)

        return {"message": "Product removed from favorites"}, 200
