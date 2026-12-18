from clients.base_client import BaseClient


# /users plus the nested posts endpoint
class UsersClient(BaseClient):
    resource = "users"

    def posts(self, user_id):
        return self._request("GET", f"/{user_id}/posts")
