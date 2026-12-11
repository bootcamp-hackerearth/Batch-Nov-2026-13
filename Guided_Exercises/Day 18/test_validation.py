
import requests

url = "http://127.0.0.1:5000/trainees"

test_cases = [
    None,
    {},
    {"name": 123, "score": 90},
    {"name": "Alice", "score": 200},
    {"name": "A" * 51, "score": 90},
    {"name": "Alice", "score": "92"},
    {"name": "Alice", "score": 90}
]

for data in test_cases:
    response = requests.post(url, json=data)

    print("\nInput:", data)
    print("Status:", response.status_code)
    print("Response:", response.json())
