from config.settings import BASE_URL
from api.base_api import BaseApi


class UsersApi(BaseApi):
    def __init__(self):
        super().__init__(BASE_URL)

    def get_user(self, user_id):
        return self.get(f"/users/{user_id}")

    def create_user(self, body):
        return self.post("/users", body)

    def update_user(self, user_id, body):
        return self.put(f"/users/{user_id}", body)

    def delete_user(self, user_id):
        return self.delete(f"/users/{user_id}")
    