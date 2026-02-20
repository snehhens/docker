import requests

response = requests.post(
    "http://localhost:5000/add",
    json={"a": 10, "b": 20}
)

print("Client received:", response.json())
