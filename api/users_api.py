from api.base_api import BaseApi
class UsersApi(BaseApi):
    def get_user(self, user_id):
        return self.get(f"/users/{user_id}")
    def create_user(self, body):
        return self.post(f"/users", body)
    def update_user(self, user_id, body):
        return self.put(f"/users/{user_id}", body)
    def delete_user(self, user_id):
        return self.delete(f"/users/{user_id}")
    