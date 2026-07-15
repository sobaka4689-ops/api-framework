from services.users_services import UsersServices
from unittest.mock import Mock
import pytest
def test_404(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.get_user.return_value = response
    response.status_code = 404
    with pytest.raises(LookupError):
        service.get_user(1)
    users_api.get_user.assert_called_once_with(1)
    response.json.assert_not_called()
def test_get_user_runtime_error(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.get_user.return_value = response
    response.status_code = 400
    with pytest.raises(RuntimeError):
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
def test_get_user_sucessfull(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.get_user.return_value = response
    response.status_code = 200
    response.json.return_value = {"name": "Dima", "email": "fff@gmail.com"}
    result = service.get_user(1)
    response.json.assert_called_once()
    assert result == {"name": "Dima", "email": "fff@gmail.com"}
    users_api.get_user.assert_called_once_with(1)

def test_create_user_runtime_error(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.create_user.return_value = response
    response.status_code = 404
    with pytest.raises(RuntimeError):
        service.create_user({"name": "Dima", "email": "fff@gmail.com"})
    users_api.create_user.assert_called_once_with({"name": "Dima", "email": "fff@gmail.com"})
def test_create_user_timeout_error(users_service):
    service, users_api = users_service
    users_api.create_user.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.create_user({"name": "Dima", "email": "fff@gmail.com"})
    users_api.create_user.assert_called_once_with({"name": "Dima", "email": "fff@gmail.com"})
def test_create_user_connection_error(users_service):
    service, users_api = users_service
    users_api.create_user.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.create_user({"name": "Dima", "email": "fff@gmail.com"})
    users_api.create_user.assert_called_once_with({"name": "Dima", "email": "fff@gmail.com"})
def test_create_user_sucessfull(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.create_user.return_value = response
    response.status_code = 201
    response.json.return_value = {"name": "Dima", "email": "fff@gmail.com"}
    result = service.create_user({"name": "Dima", "email": "fff@gmail.com"})
    users_api.create_user.assert_called_once_with({"name": "Dima", "email": "fff@gmail.com"})
    assert result == {"name": "Dima", "email": "fff@gmail.com"}
    response.json.assert_called_once()
def test_update_user_runtime_error(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.update_user.return_value = response
    response.status_code = 400
    with pytest.raises(RuntimeError):
        service.update_user(1, {"name": "Dima", "email": "fff@gmail.com"})
    users_api.update_user.assert_called_once_with(1, {"name": "Dima", "email": "fff@gmail.com"})
def test_update_user_timeout_error(users_service):
    service, users_api = users_service
    users_api.update_user.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.update_user(1, {"name": "Dima", "email": "fff@gmail.com"})
    users_api.update_user.assert_called_once_with(1, {"name": "Dima", "email": "fff@gmail.com"})
def test_update_user_connection_error(users_service):
    service, users_api = users_service
    users_api.update_user.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.update_user(1, {"name": "Dima", "email": "fff@gmail.com"})
    users_api.update_user.assert_called_once_with(1, {"name": "Dima", "email": "fff@gmail.com"})
def test_sucessfull_update(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.update_user.return_value = response
    response.status_code = 200
    response.json.return_value = {"name": "Dima", "email": "fff@gmail.com"}
    result = service.update_user(1, {"name": "Dima", "email": "fff@gmail.com"})
    users_api.update_user.assert_called_once_with(1, {"name": "Dima", "email": "fff@gmail.com"})
    response.json.assert_called_once()
    assert result == {"name": "Dima", "email": "fff@gmail.com"}
def test_delete_user_runtime_error(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.delete_user.return_value = response
    response.status_code = 404
    with pytest.raises(RuntimeError):
        service.delete_user(1)
    users_api.delete_user.assert_called_once_with(1)
def test_delete_user_timeout_error(users_service):
    service, users_api = users_service
    users_api.delete_user.side_effect = TimeoutError
    with pytest.raises(TimeoutError):
        service.delete_user(1)
    users_api.delete_user.assert_called_once_with(1)
def test_delete_user_connection_error(users_service):
    service, users_api = users_service
    users_api.delete_user.side_effect = ConnectionError
    with pytest.raises(ConnectionError):
        service.delete_user(1)
    users_api.delete_user.assert_called_once_with(1)
def test_sucessfull_delete(users_service):
    service, users_api = users_service
    response = Mock()
    users_api.delete_user.return_value = response
    response.status_code = 200
    result = service.delete_user(1) 
    users_api.delete_user.assert_called_once_with(1)
    assert result is True

