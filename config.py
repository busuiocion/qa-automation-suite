import os

# where tests point by default. override to run against another environment:
# BASE_URL=https://staging.example.com pytest
BASE_URL = os.getenv("BASE_URL", "https://conformaccess.net")
API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")