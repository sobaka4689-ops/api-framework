import requests
from config.settings import BASE_URL
from config.settings import BASE_URL_PRODUCTS
class BaseApi:
    def get(self, endpoint, params=None):
        response = requests.get(f"{BASE_URL}{endpoint}")
        return response
    def post(self, endpoint, body, params=None):
        response = requests.post(f"{BASE_URL}{endpoint}", json=body)
        return response
    def put(self, endpoint, body, params=None):
        response = requests.put(f"{BASE_URL}{endpoint}", json=body)
        return response
    def delete(self, endpoint, params=None):
        response = requests.delete(f"{BASE_URL}{endpoint}")
        return response
class BaseApiProducts:
    def get(self, endpoint, params=None):
        response = requests.get(f"{BASE_URL_PRODUCTS}{endpoint}")
        return response
    def post(self, endpoint, body, params=None):
        response = requests.post(f"{BASE_URL_PRODUCTS}{endpoint}", json=body)
        return response
    def put(self, endpoint, body, params=None):
        response = requests.put(f"{BASE_URL_PRODUCTS}{endpoint}", json=body)
        return response
    def delete(self, endpoint, params=None):
        response = requests.delete(f"{BASE_URL_PRODUCTS}{endpoint}")
        return response

