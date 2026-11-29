import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# happy path, user exists
def test_get_user_returns_200():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200


# response body has the right user and a valid looking email
def test_get_user_returns_correct_data():
    response = requests.get(f"{BASE_URL}/users/1")
    data = response.json()
    assert data["id"] == 1
    assert "email" in data
    assert "@" in data["email"]


# list endpoint, jsonplaceholder always has 10 users
def test_get_all_users_returns_10():
    response = requests.get(f"{BASE_URL}/users")
    users = response.json()
    assert len(users) == 10


# negative case, missing user should be 404
def test_missing_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/9999")
    assert response.status_code == 404