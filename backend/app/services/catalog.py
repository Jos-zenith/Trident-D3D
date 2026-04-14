from pathlib import Path
import json


def load_catalog() -> list[dict]:
    data_path = Path(__file__).resolve().parents[2] / "data" / "datasets.sample.json"
    if not data_path.exists():
        return []

    with data_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, list):
        return data
    return []
