import requests

BASE = "http://127.0.0.1:8000"

def safe_print(response):
    try:
        print(response.json())
    except Exception:
        print("Non-JSON response:", response.text)

print("CREATE")
safe_print(requests.post(f"{BASE}/users", json={
    "id": 1,
    "name": "Alice",
    "email": "alice@mail.com"
}))

print("\nREAD")
safe_print(requests.get(f"{BASE}/users/1"))

print("\nUPDATE")
safe_print(requests.put(f"{BASE}/users", json={
    "id": 1,
    "name": "Alice Updated",
    "email": "alice.updated@mail.com"
}))

print("\nDELETE")
safe_print(requests.delete(f"{BASE}/users/1"))
