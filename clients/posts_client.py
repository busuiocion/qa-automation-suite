from clients.base_client import BaseClient


# /posts, jsonplaceholder fakes the writes so nothing is really saved
class PostsClient(BaseClient):
    resource = "posts"

    def create(self, data):
        return self._request("POST", json=data)

    def replace(self, post_id, data):
        return self._request("PUT", f"/{post_id}", json=data)

    def patch(self, post_id, data):
        return self._request("PATCH", f"/{post_id}", json=data)

    def delete(self, post_id):
        return self._request("DELETE", f"/{post_id}")
