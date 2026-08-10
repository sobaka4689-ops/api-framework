from flask import Flask, request

INITIAL_PRODUCTS = [
    {
        "id": 1,
        "name": "Keyboard",
        "price": 100,
        "stock": 5,
    },
    {
        "id": 2,
        "name": "Mouse",
        "price": 50,
        "stock": 20,
    },
    {
        "id": 3,
        "name": "Monitor",
        "price": 350,
        "stock": 2,
    },
]

products = [product.copy() for product in INITIAL_PRODUCTS]

app = Flask(__name__)

@app.post("/test/reset")
def reset_products():
    products.clear()
    products.extend(
        product.copy() for product in INITIAL_PRODUCTS
    )
    return {"status": "reset"}, 200


@app.get("/products")
def get_products():
    return products, 200


@app.get("/products/<product_id>")
def get_product_by_id(product_id):

    for product in products:
        if product["id"] == int(product_id):
            return product, 200

    return {"error": "Product not found"}, 404


@app.post("/products")
def create_product():

    body = request.get_json()

    name = body.get("name")
    price = body.get("price")
    stock = body.get("stock")

    if not name:
        return {"error": "name not found"}, 400

    if price is None:
        return {"error": "price not found"}, 400

    if stock is None:
        return {"error": "stock not found"}, 400

    if price < 0:
        return {"error": "price should be positive"}, 400

    if stock < 0:
        return {"error": "stock should be positive"}, 400

    new_product = {
        "id": max(product["id"] for product in products) + 1,
        "name": name,
        "price": price,
        "stock": stock
    }

    products.append(new_product)

    return new_product, 201


@app.put("/products/<product_id>")
def update_product(product_id):

    body = request.get_json()

    name = body.get("name")
    price = body.get("price")
    stock = body.get("stock")

    if not name or price is None or stock is None:
        return {"error": "bad value"}, 400

    if price < 0 or stock < 0:
        return {"error": "bad value"}, 400

    for product in products:
        if product["id"] == int(product_id):
            product.update(body)
            return product, 200

    return {"error": "product not found"}, 404


@app.delete("/products/<int:product_id>")
def delete_product(product_id):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return "", 200

    return {"error": "product not found"}, 404


if __name__ == "__main__":
    app.run(debug=True)
