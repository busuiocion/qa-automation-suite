import pytest

from clients.posts_client import PostsClient
from clients.users_client import UsersClient


@pytest.fixture
def users(api):
    return UsersClient(api)


# known user comes back with the right data
@pytest.mark.smoke
def test_get_user(users):
    r = users.get(1)
    assert r.status_code == 200
    assert r.json()["name"] == "Leanne Graham"
    assert r.json()["email"] == "Sincere@april.biz"


# full list
def test_list_users(users):
    r = users.list()
    assert r.status_code == 200
    assert len(r.json()) == 10


# user that doesn't exist
def test_missing_user_returns_404(users):
    assert users.get(999).status_code == 404


# nested endpoint and the filter should return the same posts
def test_user_posts_match_posts_filter(users, api):
    nested = users.posts(1).json()
    filtered = PostsClient(api).list(userId=1).json()
    assert nested == filtered


# basic speed check, loose so it doesn't flake in CI
def test_user_response_time(users):
    r = users.get(1)
    assert r.elapsed.total_seconds() < 2


pytestmark = pytest.mark.api
