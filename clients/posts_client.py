from config import API_URL


# small wrapper around /posts so tests don't build urls themselves
class PostsClient:
    def __init__(self, session, timeout=10):
        self.session = session
        self.timeout = timeout
        self.url = f"{API_URL}/posts"

    # read
    def get(self, post_id):
        return self.session.get(f"{self.url}/{post_id}", timeout=self.timeout)

    def list(self, **filters):
        return self.session.get(self.url, params=filters, timeout=self.timeout)

    # write, jsonplaceholder fakes these so nothing is really saved
    def create(self, data):
        return self.session.post(self.url, json=data, timeout=self.timeout)

    def replace(self, post_id, data):
        return self.session.put(f"{self.url}/{post_id}", json=data, timeout=self.timeout)

    def patch(self, post_id, data):
        return self.session.patch(f"{self.url}/{post_id}", json=data, timeout=self.timeout)

    def delete(self, post_id):
        return self.session.delete(f"{self.url}/{post_id}", timeout=self.timeout)