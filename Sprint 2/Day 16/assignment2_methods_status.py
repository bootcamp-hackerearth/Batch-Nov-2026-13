
import requests

url = "https://jsonplaceholder.typicode.com/posts"

get1 = requests.get(url + "/1")
get2 = requests.get(url + "/1")

print("FIRST GET:", get1.status_code)
print("SECOND GET:", get2.status_code)

print("Are responses identical?", get1.json() == get2.json())


post_data = {
    "title": "Python Learning",
    "body": "Learning HTTP methods",
    "userId": 1
}

post1 = requests.post(url, json=post_data)
post2 = requests.post(url, json=post_data)

print("\nFIRST POST ID:", post1.json()["id"])
print("SECOND POST ID:", post2.json()["id"])


# 200 - OK
response_200 = requests.get(url + "/1")
print("\n200 - SUCCESS:", response_200.status_code)

# 201 - Created
response_201 = requests.post(url, json=post_data)
print("201 - SUCCESS:", response_201.status_code)

# 404 - Not Found
response_404 = requests.get(url + "/999999")
print("404 - CLIENT ERROR:", response_404.status_code)

# 405 - Method Not Allowed
# POST is not allowed on the HTTPBin /get endpoint.
response_405 = requests.post("https://httpbin.org/get")
print("405 - CLIENT ERROR:", response_405.status_code)


def classify_status(code: int) -> str:

    if 200 <= code < 300:
        return "success"

    elif 400 <= code < 500:
        return "client error"

    elif 500 <= code < 600:
        return "server error"

    else:
        return "unknown"

print("\nSTATUS CLASSIFICATION:")

print(200, classify_status(200))
print(201, classify_status(201))
print(404, classify_status(404))
print(405, classify_status(405))

def would_retry(method: str, status_code: int) -> bool:

    method = method.upper()

    if method in ["GET", "PUT", "DELETE"]:
        if status_code in [408, 429, 500, 502, 503, 504]:
            return True

    return False

print("\nRETRY TESTS:")

print("GET, 500:", would_retry("GET", 500))
print("PUT, 503:", would_retry("PUT", 503))
print("DELETE, 502:", would_retry("DELETE", 502))
print("POST, 500:", would_retry("POST", 500))
print("GET, 404:", would_retry("GET", 404))

