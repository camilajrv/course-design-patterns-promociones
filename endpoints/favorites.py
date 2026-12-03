from flask_restful import Resource, reqparse

from endpoints.decorators.auth_required import require_auth


class FavoritesResource(Resource):
    def __init__(self, favorite_service):
        self.favorite_service = favorite_service

    @require_auth
    def get(self):
        return self.favorite_service.get_favorites()

    @require_auth
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "user_id",
            type=int,
            required=True,
            help="User ID is required"
        )
        parser.add_argument(
            "product_id",
            type=int,
            required=True,
            help="Product ID is required"
        )
        args = parser.parse_args()

        return self.favorite_service.add_favorite(
            args["user_id"],
            args["product_id"]
        )

    @require_auth
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "user_id",
            type=int,
            required=True,
            help="User ID is required"
        )
        parser.add_argument(
            "product_id",
            type=int,
            required=True,
            help="Product ID is required"
        )
        args = parser.parse_args()

        return self.favorite_service.remove_favorite(
            args["user_id"],
            args["product_id"]
        )
