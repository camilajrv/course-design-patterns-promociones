from flask import request
from flask_restful import Resource, reqparse

from endpoints.decorators.auth_required import require_auth


class ProductsResource(Resource):
    def __init__(self, product_service):
        self.product_service = product_service

    @require_auth
    def get(self, product_id=None):
        if product_id is not None:
            return self.product_service.get_product_by_id(product_id)

        category_filter = request.args.get("category")

        if category_filter:
            return self.product_service.get_products(category_filter)

        return self.product_service.get_products()

    @require_auth
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "name",
            type=str,
            required=True,
            help="Name of the product"
        )
        parser.add_argument(
            "category",
            type=str,
            required=True,
            help="Category of the product"
        )
        parser.add_argument(
            "price",
            type=float,
            required=True,
            help="Price of the product"
        )
        args = parser.parse_args()

        return self.product_service.create_product(
            args["name"],
            args["category"],
            args["price"]
        )
