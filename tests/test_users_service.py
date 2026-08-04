import pytest
from unittest.mock import Mock

from services.users_service import UserService
from exceptions.exceptions import NotFoundError, ServerError


def test_get_user_not_found(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.get_user.return_value = response
    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.get_user(1)

    users_api.get_user.assert_called_once_with(1)
    response.json.assert_not_called()


def test_get_user_server_error(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.get_user.return_value = response
    response.status_code = 400

    with pytest.raises(ServerError):
        service.get_user(1)

    users_api.get_user.assert_called_once_with(1)


def test_get_user_timeout_error(users_service):
    service, users_api = users_service

    users_api.get_user.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.get_user(1)

    users_api.get_user.assert_called_once_with(1)


def test_get_user_connection_error(users_service):
    service, users_api = users_service

    users_api.get_user.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.get_user(1)

    users_api.get_user.assert_called_once_with(1)


def test_get_user_successful(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.get_user.return_value = response

    response.status_code = 200
    response.json.return_value = {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    result = service.get_user(1)

    assert result == {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    response.json.assert_called_once()
    users_api.get_user.assert_called_once_with(1)


def test_create_user_server_error(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.create_user.return_value = response
    response.status_code = 500

    with pytest.raises(ServerError):
        service.create_user(
            {
                "name": "Dima",
                "email": "fff@gmail.com",
            }
        )

    users_api.create_user.assert_called_once()


def test_create_user_timeout_error(users_service):
    service, users_api = users_service

    users_api.create_user.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.create_user(
            {
                "name": "Dima",
                "email": "fff@gmail.com",
            }
        )

    users_api.create_user.assert_called_once()


def test_create_user_connection_error(users_service):
    service, users_api = users_service

    users_api.create_user.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.create_user(
            {
                "name": "Dima",
                "email": "fff@gmail.com",
            }
        )

    users_api.create_user.assert_called_once()


def test_create_user_successful(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.create_user.return_value = response

    response.status_code = 201
    response.json.return_value = {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    result = service.create_user(
        {
            "name": "Dima",
            "email": "fff@gmail.com",
        }
    )

    assert result == {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    response.json.assert_called_once()
    users_api.create_user.assert_called_once()


def test_update_user_not_found(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.update_user.return_value = response
    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.update_user(
            1,
            {
                "name": "Dima",
                "email": "fff@gmail.com",
            },
        )


def test_update_user_server_error(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.update_user.return_value = response
    response.status_code = 400

    with pytest.raises(ServerError):
        service.update_user(
            1,
            {
                "name": "Dima",
                "email": "fff@gmail.com",
            },
        )


def test_update_user_timeout_error(users_service):
    service, users_api = users_service

    users_api.update_user.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.update_user(1, {})


def test_update_user_connection_error(users_service):
    service, users_api = users_service

    users_api.update_user.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.update_user(1, {})


def test_update_user_successful(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.update_user.return_value = response

    response.status_code = 200
    response.json.return_value = {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    result = service.update_user(
        1,
        {
            "name": "Dima",
            "email": "fff@gmail.com",
        },
    )

    assert result == {
        "name": "Dima",
        "email": "fff@gmail.com",
    }

    response.json.assert_called_once()
    users_api.update_user.assert_called_once_with(
        1,
        {
            "name": "Dima",
            "email": "fff@gmail.com",
        },
    )


def test_delete_user_not_found(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.delete_user.return_value = response
    response.status_code = 404

    with pytest.raises(NotFoundError):
        service.delete_user(1)


def test_delete_user_server_error(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.delete_user.return_value = response
    response.status_code = 500

    with pytest.raises(ServerError):
        service.delete_user(1)


def test_delete_user_timeout_error(users_service):
    service, users_api = users_service

    users_api.delete_user.side_effect = TimeoutError

    with pytest.raises(TimeoutError):
        service.delete_user(1)


def test_delete_user_connection_error(users_service):
    service, users_api = users_service

    users_api.delete_user.side_effect = ConnectionError

    with pytest.raises(ConnectionError):
        service.delete_user(1)


def test_delete_user_successful(users_service):
    service, users_api = users_service

    response = Mock()
    users_api.delete_user.return_value = response
    response.status_code = 200

    result = service.delete_user(1)

    assert result is True
    users_api.delete_user.assert_called_once_with(1)

