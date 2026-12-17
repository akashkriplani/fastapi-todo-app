from .utils import *
from ..routers.users import get_db
from ..routers.auth import get_current_user
from starlette import status
from ..routers.users import bcryptContext

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

def test_return_user(test_user):
    response = client.get("/user")
    assert response.status_code == status.HTTP_200_OK
    assert response.json().get('username') == 'johndoetest'
    assert response.json().get('email') == 'johndoetest@example.com'
    hashed_password = response.json().get("hashed_password")
    assert bcryptContext.verify("test@123!", hashed_password)
    assert response.json().get('first_name') == 'John'
    assert response.json().get('last_name') == 'Doe'
    assert response.json().get('role') == 'admin'
    assert response.json().get('phone_number') == '(111)-111-1111'
    
def test_change_password_success(test_user):
    response = client.put('/user/password', json={"password": "test@123!", "new_password": "newpass@123!"})
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
def test_change_password_invalid_current_password(test_user):
    response = client.put('/user/password', json={"password": "wrongpassword", "new_password": "newpass@123!"})
    assert response.status_code == status.HTTP_401_UNAUTHORIZED
    assert response.json() == {"detail": "Error on password change."}
    
def test_change_phone_number_success(test_user):
    response = client.put('/user/phone-number/1234567890')
    assert response.status_code == status.HTTP_204_NO_CONTENT