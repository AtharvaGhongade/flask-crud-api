import requests
BASE = "http://127.0.0.1:5000"

r = requests.post(f"{BASE}/books", json={"title":"Python Basics","author":"You","price":199})
print("POST:", r.status_code, r.json())

r = requests.get(f"{BASE}/books")
print("GET /books:", r.status_code, r.json())

r = requests.put(f"{BASE}/books/1", json={"price":249})
print("PUT /books/1:", r.status_code, r.json())

r = requests.get(f"{BASE}/books/1")
print("GET /books/1:", r.status_code, r.json())

r = requests.delete(f"{BASE}/books/1")
print("DELETE /books/1:", r.status_code, r.json())
