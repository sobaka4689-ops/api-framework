import requests


class BaseApi:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json"
        })
    def get(self, endpoint: str, params=None):
        return self.session.get(
            f"{self.base_url}{endpoint}",
            params=params,
            timeout=10
        )

    def post(self, endpoint: str, body=None, params=None):
        return self.session.post(
            f"{self.base_url}{endpoint}",
            json=body,
            params=params,
            timeout=10
        )

    def put(self, endpoint: str, body=None, params=None):
        return self.session.put(
            f"{self.base_url}{endpoint}",
            json=body,
            params=params,
            timeout=10
        )

    def delete(self, endpoint: str, params=None):
        return self.session.delete(
            f"{self.base_url}{endpoint}",
            params=params,
            timeout=10
        )

