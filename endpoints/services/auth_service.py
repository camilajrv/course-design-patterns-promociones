class AuthService:

    VALID_TOKEN = 'abcd1234'

    def is_valid_token(self, token):
        return token == self.VALID_TOKEN