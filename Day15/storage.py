
import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).with_name("data.json")


def save_data(data: dict[str, Any]) -> None:
    """Save account data to a JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_data() -> dict[str, Any]:
    """Load account data from a JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            return {}

        return data

    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}
