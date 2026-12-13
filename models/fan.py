from models.user import User

class Fan(User):

    def __init__(
            self,
            user_id: str,
            username: str,
            email: str,
            favorite_club: str = "Unassinged",
    ):
        super().__init__(user_id, username, email)
        self.favorite_club = favorite_club
        self._predictions = []
        self._watchlist = []

    @property
    def favorite_club(self) -> str:
        return self._favorite_club

    @favorite_club.setter
    def favorite_club(self, value: str) -> None:
        cleaned = str(value).strip()
        self._favorite_club = cleaned if cleaned else "Unassigned"

    @property
    def predictions(self) -> list:
        return list(self._predictions)

    @property
    def watchlist(self) -> list:
        return list(self._watchlist)

    @property
    def total_points(self) -> int:
        return sum(pred.points_awarded for pred in self._predictions)

    def get_role(self) -> str:
        return "fan"

    def add_prediction(self, prediction) -> None:
        if prediction not in self._predictions:
            self._predictions.append(prediction)

    def remove_prediction(self, prediction_id: str) -> bool:
        for pred in self._predictions:
            if pred.prediction_id == prediction_id:
                self._predictions.remove(pred)
                return True
            return False

    def toggle_watchlist(self, match) -> bool:
        if match in self._watchlist:
            self._watchlist.remove(match)
            match.remove_watcher(self)
            return False
        self._watchlist.append(match)
        match.add_watcher(self)
        return True

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update(
            {
                "favorite_club": self.favorite_club,
                "watchlist_match_ids": [m.match_id for m in self.watchlist],
            }
        )
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Fan":
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            email=data["email"],
            favorite_club=data.get("favorite_club", "Unassigned"),
        )