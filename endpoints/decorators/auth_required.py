from functools import wraps

from flask import request

from endpoints.services.auth_service import AuthService


def require_auth(method):
    """Protect a resource method with the API's existing token validation."""

    @wraps(method)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return {"message": "Unauthorized access token not found"}, 401

        if not AuthService().is_valid_token(token):
            return {"message": "Unauthorized invalid token"}, 401

        return method(*args, **kwargs)

    return wrapper
