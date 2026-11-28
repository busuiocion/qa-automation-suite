import requests

# One shared base URL. If the API moves, you change it in one place.
BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user_returns_200():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200


def test_get_user_returns_correct_data():
    response = requests.get(f"{BASE_URL}/users/1")
    data = response.json()          # turns the JSON body into a Python dictionary
    assert data["id"] == 1          # we asked for user 1, so we should get user 1
    assert "email" in data          # the field must exist
    assert "@" in data["email"]     # and look like an email


def test_get_all_users_returns_10():
    response = requests.get(f"{BASE_URL}/users")
    users = response.json()         # this time it's a LIST of dictionaries
    assert len(users) == 10


def test_missing_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/9999")
    assert response.status_code == 404   # a user that doesn't exist must give "Not Found"