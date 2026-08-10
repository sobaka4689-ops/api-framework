# API Test Cases

## Products API

### TC-PROD-001 — Get all products

**Method:** GET
**Endpoint:** `/products`

**Preconditions:**

- API server is running.
- Default products are available.

**Steps:**

1. Send GET request to `/products`.

**Expected Result:**

- Response status code is `200`.
- Response contains a list of products.
- List contains 3 products.

---

### TC-PROD-002 — Get product by existing ID

**Method:** GET
**Endpoint:** `/products/{product_id}`

**Test Data:**

- `product_id = 1`

**Steps:**

1. Send GET request to `/products/1`.

**Expected Result:**

- Response status code is `200`.
- Response contains product with ID `1`.
- Product name is `Keyboard`.
- Product price is `100`.
- Product stock is `5`.

---

### TC-PROD-003 — Get product by non-existing ID

**Method:** GET
**Endpoint:** `/products/{product_id}`

**Test Data:**

- `product_id = 999`

**Steps:**

1. Send GET request to `/products/999`.

**Expected Result:**

- Response status code is `404`.
- Response contains an error indicating that the product was not found.

---

### TC-PROD-004 — Verify required product fields

**Method:** GET
**Endpoint:** `/products`

**Steps:**

1. Send GET request to `/products`.
2. Check every product in the response.

**Expected Result:**
Every product contains the following fields:

- `id`
- `name`
- `price`
- `stock`

---

### TC-PROD-005 — Create product with valid data

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 200,
  "stock": 5
}
```

**Steps:**

1. Send POST request with valid product data.

**Expected Result:**

- Response status code is `201`.
- Response contains the created product.
- `id` is returned and is an integer.
- Product name is `Dima`.

---

### TC-PROD-006 — Create product without name

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "price": 200,
  "stock": 5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not created.

---

### TC-PROD-007 — Create product without price

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "name": "Dima",
  "stock": 5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not created.

---

### TC-PROD-008 — Create product without stock

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 200
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not created.

---

### TC-PROD-009 — Create product with negative stock

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 350,
  "stock": -5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not created.

---

### TC-PROD-010 — Create product with negative price

**Method:** POST
**Endpoint:** `/products`

**Request Body:**

```json
{
  "name": "Dima",
  "price": -350,
  "stock": 5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not created.

---

### TC-PROD-011 — Update existing product

**Method:** PUT
**Endpoint:** `/products/{product_id}`

**Test Data:**

- `product_id = 1`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 120,
  "stock": 5
}
```

**Expected Result:**

- Response status code is `200`.
- Product ID remains `1`.
- Product name is updated to `Dima`.
- Product price is updated to `120`.

---

### TC-PROD-012 — Update product with missing required field

**Method:** PUT
**Endpoint:** `/products/{product_id}`

**Request Body:**

```json
{
  "price": 120,
  "stock": 5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not updated.

---

### TC-PROD-013 — Update product with negative value

**Method:** PUT
**Endpoint:** `/products/{product_id}`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 120,
  "stock": -5
}
```

**Expected Result:**

- Response status code is `400`.
- Product is not updated.

---

### TC-PROD-014 — Update non-existing product

**Method:** PUT
**Endpoint:** `/products/{product_id}`

**Test Data:**

- `product_id = 999`

**Request Body:**

```json
{
  "name": "Dima",
  "price": 120,
  "stock": 5
}
```

**Expected Result:**

- Response status code is `404`.
- Product is not updated.

---

### TC-PROD-015 — Delete existing product

**Method:** DELETE
**Endpoint:** `/products/{product_id}`

**Steps:**

1. Create a new product.
2. Save the returned product ID.
3. Send DELETE request for this ID.
4. Send GET request for the deleted product.

**Expected Result:**

- DELETE response status code is `200`.
- Subsequent GET request returns `404`.
- Product is no longer available.

---

## Users API

### TC-USER-001 — Get existing user

**Method:** GET
**Endpoint:** `/users/{user_id}`

**Test Data:**

- `user_id = 1`

**Steps:**

1. Send GET request to `/users/1`.

**Expected Result:**

- Response status code is `200`.
- Response is a JSON object.
- `id` equals `1`.
- `email` equals `Sincere@april.biz`.
- `id` is an integer.
- `email` is a string.
- Email contains `@`.

---

## Service Layer Tests

The service-layer tests are automated unit tests and are **not included as separate manual API test cases**.

They verify framework behavior such as:

- handling `400` responses;
- handling `404` responses;
- handling `500` responses;
- handling connection errors;
- handling timeout errors;
- correct API method invocation;
- correct exception mapping;
- successful response processing.
