from api.users_api import UsersApi

class UsersServices:
    def __init__(self, users_api: UsersApi):
        self.users_api = users_api
    def get_user(self, user_id):
        response = self.users_api.get_user(user_id)
        if response.status_code == 404:
            raise LookupError
        if response.status_code != 200:
            raise RuntimeError
        return response.json()
    def create_user(self, body):
        response = self.users_api.create_user(body)
        if response.status_code != 201:
            raise RuntimeError
        return response.json()
    def update_user(self, user_id, body):
        response = self.users_api.update_user(user_id, body)
        if response.status_code != 200:
            raise RuntimeError
        return response.json()
    def delete_user(self, user_id):
        response = self.users_api.delete_user(user_id)
        if response.status_code != 200:
            raise RuntimeError
        return True
        



users_api = UsersApi()
service = UsersServices(users_api)

