
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

resp = requests.get(url)

print("1. METHOD:")
print(resp.request.method)

print("\n2. URL / PATH:")
print(resp.request.url)

print("\n3. REQUEST HEADERS:")
print(dict(resp.request.headers))

print("\n4. STATUS CODE:")
print(resp.status_code)

print("\n5. RESPONSE HEADERS:")
print(dict(resp.headers))

print("\n6. RESPONSE BODY:")
print(resp.json())


post_data = {
    "title": "My First Post",
    "body": "Learning Python API",
    "userId": 1
}

resp_json = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=post_data
)

print("\nPOST USING JSON:")
print("Content-Type:", resp_json.request.headers.get("Content-Type"))


resp_data = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    data=post_data
)

print("\nPOST USING DATA:")
print("Content-Type:", resp_data.request.headers.get("Content-Type"))


resp_xml = requests.get(
    url,
    headers={"Accept": "application/xml"}
)

print("\nSTRETCH TASK:")
print("Requested format: application/xml")
print("Actual Content-Type:", resp_xml.headers.get("Content-Type"))
print("Response:", resp_xml.text)

