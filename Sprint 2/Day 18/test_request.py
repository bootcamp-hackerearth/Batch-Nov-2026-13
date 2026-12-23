import requests

url = "http://127.0.0.1:5000/trainees"

# Request WITH a body
response1 = requests.post(
    url,
    json={"name": "Alice", "score": 90}
)

print("WITH BODY:")
print(response1.status_code)
print(response1.json())


# Request WITHOUT a body
response2 = requests.post(url)

print("\nWITHOUT BODY:")
print(response2.status_code)
print(response2.text)