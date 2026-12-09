import requests


def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        posts = response.json()

        print("----- POST DETAILS -----")

        for post in posts[:5]:
            print("ID:", post["id"])
            print("Title:", post["title"])
            print("User ID:", post["userId"])
            print("--------------------")

    except requests.exceptions.Timeout:
        print("Request timed out!")

    except requests.exceptions.ConnectionError:
        print("Connection error!")

    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

    except ValueError:
        print("Invalid JSON response!")


fetch_posts()