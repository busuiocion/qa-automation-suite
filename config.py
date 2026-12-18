import os

# where tests point by default. override to run against another environment:
# BASE_URL=https://staging.example.com pytest
BASE_URL = os.getenv("BASE_URL", "https://conformaccess.net")
API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")

# restful-booker, public practice api with token auth
BOOKER_URL = os.getenv("BOOKER_URL", "https://restful-booker.herokuapp.com")
BOOKER_USER = os.getenv("BOOKER_USER", "admin")
BOOKER_PASS = os.getenv("BOOKER_PASS", "password123")
