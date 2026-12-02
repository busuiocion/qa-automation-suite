from config import API_URL


# happy path, user exists
def test_get_user_returns_200(api):
    response = api.get(f"{API_URL}/users/1")
    assert response.status_code == 200


# response body has the right user and a valid looking email
def test_get_user_returns_correct_data(api):
    data = api.get(f"{API_URL}/users/1").json()
    assert data["id"] == 1
    assert "@" in data["email"]


# list endpoint, jsonplaceholder always has 10 users
def test_get_all_users_returns_10(api):
    assert len(api.get(f"{API_URL}/users").json()) == 10


# negative case, missing user should be 404
def test_missing_user_returns_404(api):
    assert api.get(f"{API_URL}/users/9999").status_code == 404