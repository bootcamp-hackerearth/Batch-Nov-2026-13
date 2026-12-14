
import requests

response = requests.get(
    "http://127.0.0.1:5000/trainees",
    params={
        "status": "passing",
        "page": 1,
        "per_page": 1
    }
)

print("Status:", response.status_code)
print("Response:", response.json())
