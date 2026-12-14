import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

# 1. GET Request
resp = requests.get(url)

print("===== REQUEST ANATOMY =====")
print("Method:", resp.request.method)
print("Path / URL:", resp.request.url)
print("Request Headers:", dict(resp.request.headers))

print("\n===== RESPONSE ANATOMY =====")
print("Status Line:", resp.status_code)
print("Response Headers:", dict(resp.headers))
print("Response Body:", resp.json())


# 2. POST using json=
payload = {
    "title": "Python",
    "body": "Learning HTTP",
    "userId": 1
}

json_resp = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=payload
)

print("\n===== POST USING JSON =====")
print("Status:", json_resp.status_code)
print("Content-Type:", json_resp.request.headers.get("Content-Type"))


# 3. POST using data=
data_resp = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    data=payload
)

print("\n===== POST USING DATA =====")
print("Status:", data_resp.status_code)
print("Content-Type:", data_resp.request.headers.get("Content-Type"))

# json= automatically sends JSON and sets Content-Type to application/json.
# data= sends form-encoded data by default.

# Content-Type tells the receiver the format of the body.
# Accept tells the server which response format the client prefers.

# 4. Content negotiation using Accept header
xml_resp = requests.get(
    url,
    headers={"Accept": "application/xml"}
)

print("\n===== ACCEPT HEADER TEST =====")
print("Requested format: application/xml")
print("Actual Content-Type:", xml_resp.headers.get("Content-Type"))

# The server may ignore the requested XML format and return JSON.
# The Accept header expresses a preference; it does not guarantee the format.

# Reflection:
# Inspecting resp.request helps verify what was actually sent.
# It can rule out incorrect methods, URLs, headers, and request body formats.