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

    def save_all(self, users: list, leagues: list, matches: list, predictions: list) -> None:
        data = {
            "users": [user.to_dict() for user in users],
            "leagues": [league.to_dict() for league in leagues],
            "matches": [match.to_dict() for match in matches],
            "predictions": [pred.to_dict() for pred in predictions],
        }
        self.save_raw(data)

    def load_all(self) -> tuple[list, list, list, list]:
        raw = self.load_raw()

        leagues = [League.from_dict(item) for item in raw.get("leagues", [])]
        leagues_by_id = {lg.league_id: lg for lg in leagues}

        matches = [Match.from_dict(item) for item in raw.get("matches", [])]
        matches_by_id = {m.match_id: m for m in matches}
        for match in matches:
            league = leagues_by_id.get(match.league_id)
            if league:
                league.add_match(match)

        users = []
        users_by_id = {}
        for item in raw.get("users", []):
            if item.get("role") == "admin":
                user = Admin.from_dict(item)
            else:
                user = Fan.from_dict(item)
                for match_id in item.get("watchlist_ids", []):
                    if match_id in matches_by_id:
                        user.add_to_watchlist(matches_by_id[match_id])
            users.append(user)
            users_by_id[user.user_id] = user

        predictions = [Prediction.from_dict(item) for item in raw.get("predictions", [])]
        for pred in predictions:
            fan = users_by_id.get(pred.fan_id)
            if isinstance(fan, Fan):
                fan.add_prediction(pred)
            match = matches_by_id.get(pred.match_id)
            if match:
                match.add_prediction(pred)

        return users, leagues, matches, predictions