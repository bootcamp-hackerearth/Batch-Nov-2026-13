
import requests

BASE_URL = "http://127.0.0.1:5000/trainees"


# --------------------------------------------------
# 1. GET ALL TRAINEES
# --------------------------------------------------

print("\n========== GET ALL TRAINEES ==========")

response = requests.get(BASE_URL)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 2. GET ONE TRAINEE
# --------------------------------------------------

print("\n========== GET ONE TRAINEE ==========")

response = requests.get(f"{BASE_URL}/1")

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 3. GET NON-EXISTING TRAINEE
# --------------------------------------------------

print("\n========== GET MISSING TRAINEE ==========")

response = requests.get(f"{BASE_URL}/100")

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 4. POST - CREATE TRAINEE
# --------------------------------------------------

print("\n========== CREATE TRAINEE ==========")

response = requests.post(
    BASE_URL,
    json={"name": "Frank", "score": 88}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 5. POST - MISSING FIELDS
# --------------------------------------------------

print("\n========== MISSING FIELDS ==========")

response = requests.post(
    BASE_URL,
    json={}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 6. POST - INVALID SCORE
# --------------------------------------------------

print("\n========== INVALID SCORE ==========")

response = requests.post(
    BASE_URL,
    json={"name": "George", "score": 150}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 7. POST - DUPLICATE NAME
# --------------------------------------------------

print("\n========== DUPLICATE NAME ==========")

response = requests.post(
    BASE_URL,
    json={"name": "alice", "score": 80}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 8. PUT - REPLACE TRAINEE
# --------------------------------------------------

print("\n========== PUT PARTIAL BODY ==========")

response = requests.put(
    f"{BASE_URL}/1",
    json={"score": 85}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 9. PATCH - UPDATE TRAINEE
# --------------------------------------------------

print("\n========== PATCH PARTIAL BODY ==========")

response = requests.patch(
    f"{BASE_URL}/1",
    json={"score": 85}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 10. PUT - FULL REPLACEMENT
# --------------------------------------------------

print("\n========== PUT FULL BODY ==========")

response = requests.put(
    f"{BASE_URL}/2",
    json={"name": "Robert", "score": 90}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 11. PATCH - UPDATE NAME ONLY
# --------------------------------------------------

print("\n========== PATCH NAME ONLY ==========")

response = requests.patch(
    f"{BASE_URL}/2",
    json={"name": "Robert Smith"}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 12. FILTER PASSING TRAINEES
# --------------------------------------------------

print("\n========== FILTER PASSING TRAINEES ==========")

response = requests.get(
    BASE_URL,
    params={"status": "passing"}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 13. FILTER AND PAGINATION
# --------------------------------------------------

print("\n========== FILTER AND PAGINATION ==========")

response = requests.get(
    BASE_URL,
    params={
        "status": "passing",
        "page": 1,
        "per_page": 1
    }
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 14. SORT BY SCORE
# --------------------------------------------------

print("\n========== SORT BY SCORE ==========")

response = requests.get(
    BASE_URL,
    params={"sort_by": "score"}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 15. INVALID SORT FIELD
# --------------------------------------------------

print("\n========== INVALID SORT FIELD ==========")

response = requests.get(
    BASE_URL,
    params={"sort_by": "age"}
)

print("Status:", response.status_code)
print("Response:", response.json())


# --------------------------------------------------
# 16. DELETE TRAINEE
# --------------------------------------------------

print("\n========== DELETE TRAINEE ==========")

response = requests.delete(f"{BASE_URL}/5")

print("Status:", response.status_code)
print("Response body:", response.text)


# --------------------------------------------------
# 17. DELETE NON-EXISTING TRAINEE
# --------------------------------------------------

print("\n========== DELETE MISSING TRAINEE ==========")

response = requests.delete(f"{BASE_URL}/100")

print("Status:", response.status_code)
print("Response:", response.json())
