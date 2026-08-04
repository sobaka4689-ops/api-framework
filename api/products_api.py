from config.settings import BASE_URL
from api.base_api import BaseApi


class ProductsApi(BaseApi):
    def __init__(self):
        super().__init__(BASE_URL)

    def get_products(self):
        return self.get("/products")

    def get_product(self, product_id):
        return self.get(f"/products/{product_id}")

    def create_product(self, body):
        return self.post("/products", body)

    def update_product(self, product_id, body):
        return self.put(f"/products/{product_id}", body)

    def delete_product(self, product_id):
        return self.delete(f"/products/{product_id}")
    

    
