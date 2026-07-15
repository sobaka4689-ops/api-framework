import pytest
from api.products_api import ProductsApi
from services.users_services import UsersServices
from services.products_service import ProductsServices
@pytest.fixture
def products_api():
    return ProductsApi()
from unittest.mock import Mock
@pytest.fixture
def users_service():
    users_api = Mock()
    service = UsersServices(users_api)
    return service, users_api
@pytest.fixture
def products_service():
    products_api = Mock()
    service = ProductsServices(products_api)
    return products_api, service
