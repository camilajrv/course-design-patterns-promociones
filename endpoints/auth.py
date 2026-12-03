
from flask import request
from flask_restful import Resource

from endpoints.services.auth_service import AuthService


class AuthenticationResource(Resource):

    def post(self):
        data = request.get_json(silent=True) or {}

        username = data.get('username')
        password = data.get('password')

        if username == 'student' and password == 'desingp':
            token = AuthService.VALID_TOKEN
            return {'token': token}, 200

        return {'message': 'unauthorized'}, 401




