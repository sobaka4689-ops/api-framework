from api.products_api import ProductsApi
from exceptions.exceptions import (
    BadRequestError,
    NotFoundError,
    ServerError,
)


class ProductService:
    def __init__(self, products_api: ProductsApi):
        self.products_api = products_api

    def get_products(self):
        response = self.products_api.get_products()

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def get_product(self, product_id: int):
        response = self.products_api.get_product(product_id)

        if response.status_code == 404:
            raise NotFoundError("Product not found")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def create_product(self, body: dict):
        response = self.products_api.create_product(body)

        if response.status_code == 400:
            raise BadRequestError("Invalid product data")

        if response.status_code != 201:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def update_product(self, product_id: int, body: dict):
        response = self.products_api.update_product(product_id, body)

        if response.status_code == 404:
            raise NotFoundError("Product not found")

        if response.status_code == 400:
            raise BadRequestError("Invalid product data")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return response.json()

    def delete_product(self, product_id: int):
        response = self.products_api.delete_product(product_id)

        if response.status_code == 404:
            raise NotFoundError("Product not found")

        if response.status_code != 200:
            raise ServerError(
                f"Unexpected status code: {response.status_code}"
            )

        return True