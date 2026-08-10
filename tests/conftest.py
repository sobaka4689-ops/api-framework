import pytest
import requests

from config.settings import BASE_URL

from api.users_api import UsersApi
from api.products_api import ProductsApi

from services.users_service import UserService
from services.products_service import ProductService

from unittest.mock import Mock


@pytest.fixture(autouse=True)
def reset_products():
    response = requests.post(f"{BASE_URL}/test/reset")
    assert response.status_code == 200


@pytest.fixture
def users_api():
    return UsersApi()


@pytest.fixture
def products_api():
    return ProductsApi()


@pytest.fixture
def users_service():
    users_api = Mock()
    service = UserService(users_api)
    return service, users_api


@pytest.fixture
def products_service():
    products_api = Mock()
    service = ProductService(products_api)
    return products_api, service
