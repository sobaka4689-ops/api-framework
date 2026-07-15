from api.base_api import BaseApiProducts
class ProductsApi(BaseApiProducts):
    def get_products(self):
        return self.get("/products")
    def get_product(self, products_id):
        response = self.get(f"/products/{products_id}")
        return response
    def post_product(self, body):
        response = self.post(f"/products", body)
        return response
    def put_product(self, product_id, body):
        response = self.put(f"/products/{product_id}", body)
        return response
    def delete_product(self, product_id):
        response = self.delete(f"/products/{product_id}")
        return response

    
