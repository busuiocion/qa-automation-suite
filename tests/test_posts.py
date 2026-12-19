import json
from pathlib import Path

import pytest
from jsonschema import validate

from clients.posts_client import PostsClient

SCHEMA = json.loads((Path(__file__).parent / "schemas" / "post.json").read_text())


@pytest.fixture
def posts(api):
    return PostsClient(api)


# response matches the post contract
@pytest.mark.smoke
def test_get_post_matches_schema(posts):
    r = posts.get(1)
    assert r.status_code == 200
    assert r.headers["Content-Type"].startswith("application/json")
    validate(r.json(), SCHEMA)


# filter by user only returns that user's posts
def test_filter_by_user(posts):
    r = posts.list(userId=1)
    data = r.json()
    assert r.status_code == 200
    assert len(data) == 10
    assert all(p["userId"] == 1 for p in data)


# new post comes back with an id
def test_create_post(posts):
    payload = {"userId": 1, "title": "hello", "body": "first post"}
    r = posts.create(payload)
    assert r.status_code == 201
    assert r.json() == {**payload, "id": 101}


# PUT swaps the whole post
def test_replace_post(posts):
    payload = {"id": 1, "userId": 1, "title": "new title", "body": "new body"}
    r = posts.replace(1, payload)
    assert r.status_code == 200
    assert r.json() == payload


# PATCH changes one field and keeps the rest
def test_patch_post(posts):
    before = posts.get(1).json()
    r = posts.patch(1, {"title": "patched"})
    assert r.status_code == 200
    assert r.json() == {**before, "title": "patched"}


# delete
def test_delete_post(posts):
    assert posts.delete(1).status_code == 200


# ids that don't exist
@pytest.mark.parametrize("post_id", [0, 101, "abc", -1])
def test_missing_post_returns_404(posts, post_id):
    assert posts.get(post_id).status_code == 404


pytestmark = pytest.mark.api
