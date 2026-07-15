from services.products_service import ProductsServices
from unittest.mock import Mock
import pytest
def test_get_products_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.get_products.return_value = response
    response.status_code = 500
    with pytest.raises(ValueError):
        service.get_products()
    response.json.assert_not_called()
def test_get_products_connection_error(products_service):
    products_api, service = products_service
    products_api.get_products.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.get_products()
def test_get_products_timeout_error(products_service):
    products_api, service = products_service
    products_api.get_products.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.get_products()
def test_get_products_sucessfull(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.get_products.return_value = response
    response.status_code = 200
    response.json.return_value = [{"id": 1,"name": "Dima","price": 200,"stock": 5}]
    assert service.get_products() == [{"id": 1,"name": "Dima","price": 200,"stock": 5}]
    products_api.get_products.assert_called_once()
def test_get_product_lookup_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.get_product.return_value = response
    response.status_code = 404
    with pytest.raises(LookupError):
        service.get_product(1)
    response.json.assert_not_called()
def test_get_product_runtime_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.get_product.return_value = response
    response.status_code = 400
    with pytest.raises(RuntimeError):
        service.get_product(1)
    response.json.assert_not_called()
def test_get_product_connection_error(products_service):
    products_api, service = products_service
    products_api.get_product.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.get_product(1)
def test_get_product_timeout_error(products_service):
    products_api, service = products_service
    products_api.get_product.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.get_product(1)
def test_get_product_sucessfull(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.get_product.return_value = response
    response.status_code = 200
    response.json.return_value = {"id": 1,"name": "Dima","price": 200,"stock": 5}
    assert service.get_product(1) == {"id": 1,"name": "Dima","price": 200,"stock": 5}
    products_api.get_product.assert_called_once_with(1)
    response.json.assert_called_once()
def test_post_product_value_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.post_product.return_value = response
    response.status_code = 400
    with pytest.raises(ValueError):
        service.post_product({"name": "Dima","price": 200,"stock": 5})
    response.json.assert_not_called()
def test_post_product_runtime_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.post_product.return_value = response
    response.status_code = 404
    with pytest.raises(RuntimeError):
        service.post_product({"name": "Dima","price": 200,"stock": 5})
    response.json.assert_not_called()
def test_product_post_sucessfull(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.post_product.return_value = response
    response.status_code = 201
    response.json.return_value = {"name": "Dima","price": 200,"stock": 5}
    assert service.post_product({"name": "Dima","price": 200,"stock": 5}) == {"name": "Dima","price": 200,"stock": 5}
    products_api.post_product.assert_called_once_with({"name": "Dima","price": 200,"stock": 5})
    response.json.assert_called_once()
def test_put_product_lookup_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.put_product.return_value = response
    response.status_code = 404
    with pytest.raises(LookupError):
        service.put_product(1, {"name": "Dima","price": 200,"stock": 5})
    response.json.assert_not_called()
def test_put_product_runtime_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.put_product.return_value = response
    response.status_code = 400
    with pytest.raises(RuntimeError):
        service.put_product(1, {"name": "Dima","price": 200,"stock": 5})
    response.json.assert_not_called()
def test_put_product_connection_error(products_service):
    products_api, service = products_service
    products_api.put_product.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.put_product(1, {"name": "Dima","price": 200,"stock": 5})
def test_put_product_timeout_error(products_service):
    products_api, service = products_service
    products_api.put_product.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.put_product(1, {"name": "Dima","price": 200,"stock": 5}) 
def test_put_product_sucessfull(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.put_product.return_value = response
    response.status_code = 200
    response.json.return_value = {"name": "Dima","price": 200,"stock": 5}
    assert service.put_product(1, {"name": "Dima","price": 200,"stock": 5}) == {"name": "Dima","price": 200,"stock": 5}
    products_api.put_product.assert_called_once_with(1, {"name": "Dima","price": 200,"stock": 5})
    response.json.assert_called_once()
def test_delete_products_lookup_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.delete_product.return_value = response
    response.status_code = 404
    with pytest.raises(LookupError):
        service.delete_product(1)
    response.json.assert_not_called()
def test_delete_products_runtime_error(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.delete_product.return_value = response
    response.status_code = 400
    with pytest.raises(RuntimeError):
        service.delete_product(1)
    response.json.assert_not_called()
def test_delete_products_connection_error(products_service):
    products_api, service = products_service
    products_api.delete_product.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.delete_product(1)
def test_delete_timeout_error(products_service):
    products_api, service = products_service
    products_api.delete_product.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.delete_product(1)
def test_delete_product_sucessfull(products_service):
    products_api, service = products_service
    response = Mock()
    products_api.delete_product.return_value = response
    response.status_code = 200
    assert service.delete_product(1) is True
    products_api.delete_product.assert_called_once_with(1)


    

