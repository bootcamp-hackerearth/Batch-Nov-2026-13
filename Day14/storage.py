import json
from typing import Any


def save_data(data: dict[str, Any]) -> None:
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_data() -> dict[str, Any]:
    try:
        with open("data.json", "r", encoding="utf-8") as file:
            data: dict[str, Any] = json.load(file)
            return data

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return {}