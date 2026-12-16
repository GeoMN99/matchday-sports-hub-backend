import json
import os
from models import Admin, Fan, League, Match, Prediction


class JsonManager:
    def __init__(self, filepath: str = "data/db.json"):
        self.filepath = filepath

    def load_raw(self) -> dict:
        if not os.path.exists(self.filepath):
            return {"users": [], "leagues": [], "matches": [], "predictions": []}

        with open(self.filepath, "r", encoding="utf-8") as file:
            return json.load(file)

    def save_raw(self, data: dict) -> None:
        folder = os.path.dirname(self.filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)