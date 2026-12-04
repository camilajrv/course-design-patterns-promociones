import os

from endpoints.services.category_service import CategoryService
from endpoints.services.favorite_service import FavoriteService
from endpoints.services.product_service import ProductService
from endpoints.services.promotion_service import PromotionService
from discounts.discount_calculator import DiscountCalculator
from repositories.category_repository import CategoryRepository
from repositories.favorite_repository import FavoriteRepository
from repositories.product_repository import ProductRepository
from utils.database_connection import DatabaseConnection


DEFAULT_DATABASE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "db.json"
)


def build_dependencies(database_path=DEFAULT_DATABASE_PATH):
    """Build the application's shared persistence and service dependencies.

    All repositories share one DatabaseConnection so that updates to products,
    categories and favorites operate on the same in-memory JSON document.
    The default path is resolved relative to this file, so the application
    works regardless of the current working directory.
    """
    database = DatabaseConnection(database_path)
    database.connect()

    product_repository = ProductRepository(database)
    category_repository = CategoryRepository(database)
    favorite_repository = FavoriteRepository(database)

    return {
        "product_service": ProductService(
            product_repository,
            category_repository
        ),
        "category_service": CategoryService(category_repository),
        "favorite_service": FavoriteService(
            favorite_repository,
            product_repository
        ),
        "promotion_service": PromotionService(
            product_repository,
            DiscountCalculator
        ),
    }
