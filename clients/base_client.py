from config import API_URL


# shared http setup for every api client
class BaseClient:
    base_url = API_URL
    resource = ""

    def __init__(self, session, timeout=10):
        self.session = session
        self.timeout = timeout
        self.url = f"{self.base_url}/{self.resource}"

    # every request goes through here, so timeout and url are never forgotten
    def _request(self, method, path="", **kwargs):
        return self.session.request(method, f"{self.url}{path}", timeout=self.timeout, **kwargs)

    # reads every resource has
    def get(self, item_id):
        return self._request("GET", f"/{item_id}")

    def list(self, **filters):
        return self._request("GET", params=filters)
