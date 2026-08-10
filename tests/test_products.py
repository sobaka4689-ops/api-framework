from api.products_api import ProductsApi


def test_products(products_api):
    response = products_api.get_products()

    assert response.status_code == 200
    assert len(response.json()) == 3


def test_product_by_id(products_api):
    response = products_api.get_product(1)

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Keyboard"
    assert response.json()["price"] == 100
    assert response.json()["stock"] == 5


def test_unknown_product(products_api):
    response = products_api.get_product(999)

    assert response.status_code == 404


def test_required_fields(products_api):
    required_fields = ["id", "name", "price", "stock"]

    products = products_api.get_products().json()

    for product in products:
        for field in required_fields:
            assert field in product


def test_create_product(products_api):
    body = {
        "name": "Dima",
        "price": 200,
        "stock": 5,
    }

    response = products_api.create_product(body)

    assert isinstance(response.json()["id"], int)
    assert response.json()["name"] == "Dima"


def test_create_product_without_name(products_api):
    body = {
        "price": 200,
        "stock": 5,
    }

    response = products_api.create_product(body)

    assert response.status_code == 400


def test_create_product_without_price(products_api):
    body = {
        "name": "Dima",
        "stock": 5,
    }

    response = products_api.create_product(body)

    assert response.status_code == 400


def test_create_product_without_stock(products_api):
    body = {
        "name": "Dima",
        "price": 200,
    }

    response = products_api.create_product(body)

    assert response.status_code == 400


def test_create_product_with_negative_stock(products_api):
    body = {
        "name": "Dima",
        "price": 350,
        "stock": -5,
    }

    response = products_api.create_product(body)

    assert response.status_code == 400


def test_create_product_with_negative_price(products_api):
    body = {
        "name": "Dima",
        "price": -350,
        "stock": 5,
    }

    response = products_api.create_product(body)

    assert response.status_code == 400


def test_update_product(products_api):
    body = {
        "name": "Dima",
        "price": 120,
        "stock": 5,
    }

    response = products_api.update_product(1, body)

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Dima"
    assert response.json()["price"] != 100


def test_update_product_bad_value(products_api):
    body = {
        "price": 120,
        "stock": 5,
    }

    response = products_api.update_product(1, body)

    assert response.status_code == 400


def test_update_product_negative_value(products_api):
    body = {
        "name": "Dima",
        "price": 120,
        "stock": -5,
    }

    response = products_api.update_product(1, body)

    assert response.status_code == 400


def test_update_unknown_product(products_api):
    body = {
        "name": "Dima",
        "price": 120,
        "stock": 5,
    }

    response = products_api.update_product(999, body)

    assert response.status_code == 404


def test_delete_product(products_api):
    body = {
        "name": "Product to delete",
        "price": 100,
        "stock": 5,
    }

    create_response = products_api.create_product(body)
    assert create_response.status_code == 201

    product_id = create_response.json()["id"]

    response = products_api.delete_product(product_id)
    assert response.status_code == 200

    response = products_api.get_product(product_id)
    assert response.status_code == 404
