import pytest
from unittest.mock import Mock

from api.users_api import UsersApi
from api.products_api import ProductsApi

from services.users_service import UserService
from services.products_service import ProductService

from config.settings import BASE_URL


@pytest.fixture
def users_api():
    return UsersApi(BASE_URL)


@pytest.fixture
def products_api():
    return ProductsApi(BASE_URL)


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
