import json

def load_dataset(path: str = "data/evaluation/test_dataset.json") -> list[dict]:
    with open(path, encoding="utf-8") as file:
        return json.load(file)
    