
import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    print("USER DETAILS")
    print("ID:", data["id"])
    print("Name:", data["name"])
    print("Email:", data["email"])
    print("City:", data["address"]["city"])

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Network connection failed")

except requests.exceptions.HTTPError:
    print("HTTP error occurred")

except requests.exceptions.RequestException as error:
    print("Request failed:", error)
