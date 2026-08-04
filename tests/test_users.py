from api.users_api import UsersApi


def test_existing_user():
    users_api = UsersApi()   # <-- НЕ UsersApi(BASE_URL)

    response = users_api.get_user(1)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["email"] == "Sincere@april.biz"

    assert isinstance(data, dict)
    assert isinstance(data["id"], int)
    assert isinstance(data["email"], str)

    assert "@" in data["email"]