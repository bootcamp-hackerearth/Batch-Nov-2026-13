
import requests

BASE_URL = "http://127.0.0.1:5000/trainees"


# 1. GET all trainees
response = requests.get(BASE_URL)
print("\nGET ALL:", response.status_code, response.json())


# 2. GET one trainee
response = requests.get(f"{BASE_URL}/1")
print("\nGET ONE:", response.status_code, response.json())


# 3. POST create
response = requests.post(
    BASE_URL,
    json={"name": "David", "score": 88}
)
print("\nPOST:", response.status_code, response.json())


# 4. PUT replace
response = requests.put(
    f"{BASE_URL}/1",
    json={"name": "Alice Updated", "score": 95}
)
print("\nPUT:", response.status_code, response.json())


# 5. PATCH update
response = requests.patch(
    f"{BASE_URL}/2",
    json={"score": 85}
)
print("\nPATCH:", response.status_code, response.json())


# 6. DELETE
response = requests.delete(f"{BASE_URL}/3")
print("\nDELETE:", response.status_code, response.text)


# 7. FILTER passing trainees
response = requests.get(
    BASE_URL,
    params={"status": "passing"}
)
print("\nFILTER:", response.status_code, response.json())


# 8. PAGINATION
response = requests.get(
    BASE_URL,
    params={"page": 1, "per_page": 1}
)
print("\nPAGINATION:", response.status_code, response.json())


# 9. SORT by score
response = requests.get(
    BASE_URL,
    params={"sort_by": "score"}
)
print("\nSORT:", response.status_code, response.json())


# 10. Invalid trainee
response = requests.get(f"{BASE_URL}/999")
print("\nNOT FOUND:", response.status_code, response.json())


# 11. Invalid PUT
response = requests.put(
    f"{BASE_URL}/1",
    json={"score": 85}
)
print("\nINVALID PUT:", response.status_code, response.json())


# 12. Invalid sort
response = requests.get(
    BASE_URL,
    params={"sort_by": "age"}
)
print("\nINVALID SORT:", response.status_code, response.json())
