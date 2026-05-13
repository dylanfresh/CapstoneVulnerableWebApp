import requests

BASE_URL = "http://localhost:5000"

payloads = [
    "' OR '1'='1",
    "' OR 1=1 --",
    "admin' --",
]

print("Starting SQL Injection Tests...\n")

for payload in payloads:

    print(f"Testing payload: {payload}")

    response = requests.post(
        f"{BASE_URL}/login",
        data={
            "action": "login",
            "username": payload,
            "password": payload
        }
    )

    if "Hi admin" in response.text:
        print("SUCCESS: Injection worked")

    elif "Invalid credentials" in response.text:
        print("BLOCKED: Injection failed")

    else:
        print("UNKNOWN RESPONSE")

    print("-" * 40)