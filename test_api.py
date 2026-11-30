import requests

BASE_URL = "http://localhost:8000"

endpoints = [
    "/",
    "/health",
    "/version",
    "/predict"
]

for endpoint in endpoints:

    response = requests.get(
        BASE_URL + endpoint
    )

    print("Endpoint:", endpoint)
    print("Status:", response.status_code)
    print("Response:", response.json())
    print("-" * 40)