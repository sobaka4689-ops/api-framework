from api.users_api import UsersApi
from exceptions.exceptions import NotFoundError, ServerError


class UserService:
    def __init__(self, users_api: UsersApi):
        self.users_api = users_api

    def get_user(self, user_id: int):
        response = self.users_api.get_user(user_id)

        if response.status_code == 404:
            raise NotFoundError("User not found")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def create_user(self, body: dict):
        response = self.users_api.create_user(body)

        if response.status_code != 201:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def update_user(self, user_id: int, body: dict):
        response = self.users_api.update_user(user_id, body)

        if response.status_code == 404:
            raise NotFoundError("User not found")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def delete_user(self, user_id: int):
        response = self.users_api.delete_user(user_id)

        if response.status_code == 404:
            raise NotFoundError("User not found")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return True