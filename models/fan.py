from models.user import User


class Fan(User):
    def __init__(self, user_id: str, username: str, email: str, favorite_club: str = "None"):
        super().__init__(user_id, username, email)
        self.favorite_club = favorite_club
        self.watchlist = []                  # matches saved by this fan
        self.predictions = []                # predictions made by this fan

    def get_role(self) -> str:
        return "fan"

    def add_to_watchlist(self, match) -> None:
        if match not in self.watchlist:
            self.watchlist.append(match)

    def remove_from_watchlist(self, match_id: str) -> None:
        self.watchlist = [m for m in self.watchlist if m.match_id != match_id]

    def add_prediction(self, prediction) -> None:
        if prediction not in self.predictions:
            self.predictions.append(prediction)

    def total_points(self) -> int:
        return sum(p.points_awarded for p in self.predictions)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["favorite_club"] = self.favorite_club
        data["watchlist_ids"] = [m.match_id for m in self.watchlist]
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Fan":
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            email=data["email"],
            favorite_club=data.get("favorite_club", "None"),
        )