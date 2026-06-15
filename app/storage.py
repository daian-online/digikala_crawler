import json

def load_json(json_file: str) -> dict | None:
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print("File not found!")
        return None
    except json.JSONDecodeError:
        print("Invalid JSON format!")
        return None