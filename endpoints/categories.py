from flask_restful import Resource, reqparse

from endpoints.decorators.auth_required import require_auth


class CategoriesResource(Resource):
    def __init__(self, category_service):
        self.category_service = category_service

    @require_auth
    def get(self, category_id=None):
        if category_id is not None:
            return self.category_service.get_category_by_id(category_id)

        return self.category_service.get_categories()

    @require_auth
    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "name",
            type=str,
            required=True,
            help="Name of the category"
        )
        args = parser.parse_args()

        return self.category_service.create_category(args["name"])

    @require_auth
    def delete(self):
        parser = reqparse.RequestParser()
        parser.add_argument(
            "name",
            type=str,
            required=True,
            help="Name of the category"
        )
        args = parser.parse_args()

        return self.category_service.remove_category(args["name"])
