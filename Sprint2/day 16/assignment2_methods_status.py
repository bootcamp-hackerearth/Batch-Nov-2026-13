
import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


# 1. GET twice - GET is idempotent

get1 = requests.get(f"{BASE_URL}/1")
get2 = requests.get(f"{BASE_URL}/1")

print("===== GET REQUESTS =====")
print("First GET:", get1.status_code)
print("Second GET:", get2.status_code)
print("Responses identical:", get1.json() == get2.json())

# GET is idempotent because repeating it does not change server data.


# 2. POST twice - POST is not idempotent

POST_URL = "https://api.restful-api.dev/objects"

payload = {
    "name": "Python",
    "data": {
        "purpose": "Learning HTTP methods"
    }
}

post1 = requests.post(POST_URL, json=payload)
post2 = requests.post(POST_URL, json=payload)

print("\n===== POST REQUESTS =====")
print("First POST status:", post1.status_code)
print("First POST ID:", post1.json()["id"])

print("Second POST status:", post2.status_code)
print("Second POST ID:", post2.json()["id"])

# Each POST creates a separate resource with a new ID.
# Different IDs demonstrate that POST is not idempotent.


# 3. Trigger HTTP status codes

# 200 - Successful GET
response_200 = requests.get(f"{BASE_URL}/1")

# 201 - Successful POST
response_201 = requests.post(BASE_URL, json={
    "title": "Python",
    "body": "Learning HTTP",
    "userId": 1
})

# 404 - Resource not found
response_404 = requests.get(f"{BASE_URL}/999999")

# 400 - Bad Request
response_400 = requests.get("https://httpbin.org/status/400")


print("\n===== STATUS CODES =====")

responses = [
    ("200 - Success: OK", response_200),
    ("201 - Success: Created", response_201),
    ("404 - Client Error: Not Found", response_404),
    ("400 - Client Error: Bad Request", response_400)
]

for label, response in responses:
    print(label, "| Actual status:", response.status_code)


# 4. Classify status codes

def classify_status(code: int) -> str:

    if 200 <= code < 300:
        return "success"

    elif 400 <= code < 500:
        return "client error"

    elif 500 <= code < 600:
        return "server error"

    else:
        return "unknown"


print("\n===== STATUS CLASSIFICATION =====")

for code in [200, 201, 400, 404, 500, 100]:
    print(code, ":", classify_status(code))


# 5. Safe retry decision

def would_retry(method: str, status_code: int) -> bool:

    method = method.upper()

    if status_code >= 500 and method in ["GET", "PUT", "DELETE"]:
        return True

    return False


print("\n===== RETRY DECISIONS =====")

print("GET with 500:", would_retry("GET", 500))
print("POST with 500:", would_retry("POST", 500))
print("GET with 404:", would_retry("GET", 404))


# GET, PUT and DELETE are idempotent methods.
# They can be retried carefully after server errors.
# POST is not automatically retried because it may create duplicates.
# 404 is a client error; repeating the same request usually will not help.


# Reflection:
# Retrying every failed request three times is dangerous.
# POST may create duplicate records if the first request succeeded
# but its response was lost.
