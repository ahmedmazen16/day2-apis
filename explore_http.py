"""Explore HTTP methods and status codes using httpbin.org."""
import requests

BASE = "https://httpbin.org"

# GET: read data (with query parameters)
response = requests.get(f"{BASE}/get", params={"city": "Cairo"}, timeout=10)
print("GET status:", response.status_code)
data = response.json()  # JSON -> Python dict
print("Server saw these params:", data["args"])

# POST: create data
new_post = {"title": "My first post", "body": "Learning APIs"}
response = requests.post(f"{BASE}/post", json=new_post, timeout=10)
print("\nPOST status:", response.status_code)
print("Server received:", response.json()["json"])

# PUT: update data
updated = {"title": "Updated title", "body": "New body"}
response = requests.put(f"{BASE}/put", json=updated, timeout=10)
print("\nPUT status:", response.status_code)
print("Server received:", response.json()["json"])

# DELETE: remove data
response = requests.delete(f"{BASE}/delete", timeout=10)
print("\nDELETE status:", response.status_code)

# Status codes on purpose
print()
for code in [200, 404, 500]:
    response = requests.get(f"{BASE}/status/{code}", timeout=10)
    print(f"Asked for {code}, got {response.status_code}, ok={response.ok}")