from api.products_api import ProductsApi

class ProductsServices:
    def __init__(self, products_api: ProductsApi):
        self.products_api = products_api
    def get_products(self):
        response = self.products_api.get_products()
        if response.status_code != 200:
            raise ValueError
        return response.json()
    def get_product(self, product_id):
        response = self.products_api.get_product(product_id)
        if response.status_code == 404:
            raise LookupError("Product not found")
        if response.status_code != 200:
            raise RuntimeError
        return response.json()
    def post_product(self, body):
        response = self.products_api.post_product(body)
        if response.status_code == 400:
            raise ValueError
        if response.status_code != 201:
            raise RuntimeError
        return response.json()
    def put_product(self, product_id, body):
        response = self.products_api.put_product(product_id, body)
        if response.status_code == 404:
            raise LookupError("Product not found")
        if response.status_code != 200:
            raise RuntimeError
        return response.json()
    def delete_product(self, product_id):
        response = self.products_api.delete_product(product_id)
        if response.status_code == 404:
            raise LookupError("Product not found")
        if response.status_code != 200:
            raise RuntimeError
        return True






