from flask_restful import Resource, reqparse

from endpoints.decorators.auth_required import require_auth


class PromotionsResource(Resource):
    def __init__(self, promotion_service):
        self.promotion_service = promotion_service

    @require_auth
    def post(self, product_id):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "discount_type",
            type=str,
            required=True,
            help="Discount type is required"
        )
        parser.add_argument(
            "value",
            type=float,
            required=False
        )
        args = parser.parse_args()

        return self.promotion_service.calculate_product_discount(
            product_id,
            args["discount_type"],
            args["value"]
        )
