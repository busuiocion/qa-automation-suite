from clients.base_client import BaseClient
from config import BOOKER_URL


# restful-booker /booking, writes need a token from /auth
class BookingClient(BaseClient):
    base_url = BOOKER_URL
    resource = "booking"

    # trade username and password for a token, None if login fails
    def login(self, username, password):
        r = self.session.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
            timeout=self.timeout,
        )
        return r.json().get("token")

    def create(self, data):
        return self._request("POST", json=data)

    # this api reads the token from a cookie
    def update(self, booking_id, data, token):
        return self._request("PUT", f"/{booking_id}", json=data, cookies={"token": token})

    def patch(self, booking_id, data, token):
        return self._request("PATCH", f"/{booking_id}", json=data, cookies={"token": token})

    def delete(self, booking_id, token):
        return self._request("DELETE", f"/{booking_id}", cookies={"token": token})
