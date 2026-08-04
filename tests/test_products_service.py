import pytest
from unittest.mock import Mock

from services.products_service import ProductService
from exceptions.exceptions import (
    BadRequestError,
    NotFoundError,
    ServerError,
)


def test_get_products_error(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.get_products.return_value = response
    response.status_code = 500

    with pytest.raises(ServerError):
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


def test_get_products_successful(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.get_products.return_value = response

    response.status_code = 200
    response.json.return_value = [
        {
            "id": 1,
            "name": "Dima",
            "price": 200,
            "stock": 5,
        }
    ]

    result = service.get_products()

    assert result == [
        {
            "id": 1,
            "name": "Dima",
            "price": 200,
            "stock": 5,
        }
    ]

    products_api.get_products.assert_called_once()
    response.json.assert_called_once()


def test_get_product_not_found(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.get_product.return_value = response

    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.get_product(1)

    response.json.assert_not_called()


def test_get_product_server_error(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.get_product.return_value = response

    response.status_code = 400

    with pytest.raises(ServerError):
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


def test_get_product_successful(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.get_product.return_value = response

    response.status_code = 200
    response.json.return_value = {
        "id": 1,
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    result = service.get_product(1)

    assert result == {
        "id": 1,
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    products_api.get_product.assert_called_once_with(1)
    response.json.assert_called_once()


def test_create_product_bad_request(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.create_product.return_value = response

    response.status_code = 400

    with pytest.raises(BadRequestError):
        service.create_product(
            {
                "name": "Dima",
                "price": 200,
                "stock": 5,
            }
        )

    response.json.assert_not_called()


def test_create_product_server_error(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.create_product.return_value = response

    response.status_code = 500

    with pytest.raises(ServerError):
        service.create_product(
            {
                "name": "Dima",
                "price": 200,
                "stock": 5,
            }
        )


def test_create_product_successful(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.create_product.return_value = response

    response.status_code = 201
    response.json.return_value = {
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    result = service.create_product(
        {
            "name": "Dima",
            "price": 200,
            "stock": 5,
        }
    )

    assert result == {
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    products_api.create_product.assert_called_once_with(
        {
            "name": "Dima",
            "price": 200,
            "stock": 5,
        }
    )

    response.json.assert_called_once()


def test_update_product_not_found(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.update_product.return_value = response

    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.update_product(
            1,
            {
                "name": "Dima",
                "price": 200,
                "stock": 5,
            },
        )


def test_update_product_bad_request(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.update_product.return_value = response

    response.status_code = 400

    with pytest.raises(BadRequestError):
        service.update_product(
            1,
            {
                "name": "Dima",
                "price": 200,
                "stock": 5,
            },
        )


def test_update_product_connection_error(products_service):
    products_api, service = products_service

    products_api.update_product.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.update_product(1, {})


def test_update_product_timeout_error(products_service):
    products_api, service = products_service

    products_api.update_product.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.update_product(1, {})


def test_update_product_successful(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.update_product.return_value = response

    response.status_code = 200
    response.json.return_value = {
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    result = service.update_product(
        1,
        {
            "name": "Dima",
            "price": 200,
            "stock": 5,
        },
    )

    assert result == {
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    products_api.update_product.assert_called_once_with(
        1,
        {
            "name": "Dima",
            "price": 200,
            "stock": 5,
        },
    )

    response.json.assert_called_once()


def test_delete_product_not_found(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.delete_product.return_value = response

    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.delete_product(1)


def test_delete_product_server_error(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.delete_product.return_value = response

    response.status_code = 500

    with pytest.raises(ServerError):
        service.delete_product(1)


def test_delete_product_connection_error(products_service):
    products_api, service = products_service

    products_api.delete_product.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.delete_product(1)


def test_delete_product_timeout_error(products_service):
    products_api, service = products_service

    products_api.delete_product.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.delete_product(1)


def test_delete_product_successful(products_service):
    products_api, service = products_service

    response = Mock()
    products_api.delete_product.return_value = response

    response.status_code = 200

    result = service.delete_product(1)

    assert result is True

    products_api.delete_product.assert_called_once_with(1)


    

