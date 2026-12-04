from flask import Flask
from flask_restful import Api

from dependencies import DEFAULT_DATABASE_PATH, build_dependencies
from endpoints.auth import AuthenticationResource
from endpoints.categories import CategoriesResource
from endpoints.favorites import FavoritesResource
from endpoints.products import ProductsResource
from endpoints.promotions import PromotionsResource


def create_app(database_path=DEFAULT_DATABASE_PATH):
    app = Flask(__name__)
    api = Api(app)

    services = build_dependencies(database_path)

    api.add_resource(AuthenticationResource, "/auth")

    api.add_resource(
        ProductsResource,
        "/products",
        "/products/<int:product_id>",
        resource_class_kwargs={
            "product_service": services["product_service"]
        }
    )

    api.add_resource(
        CategoriesResource,
        "/categories",
        "/categories/<int:category_id>",
        resource_class_kwargs={
            "category_service": services["category_service"]
        }
    )

    api.add_resource(
        PromotionsResource,
        "/promotions/products/<int:product_id>/calculate",
        resource_class_kwargs={
            "promotion_service": services["promotion_service"]
        }
    )

    api.add_resource(
        FavoritesResource,
        "/favorites",
        resource_class_kwargs={
            "favorite_service": services["favorite_service"]
        }
    )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
