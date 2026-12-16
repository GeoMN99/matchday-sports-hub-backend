""" Class linking a fan's predicted scorline to a match. """

class Prediction:

    def __init__(
        self,
        prediction_id: str,
        fan_id: str,
        match_id: str,
        predicted_home: int,
        predicted_away: int,
        points_awarded: int = 0,
    ):
        self.prediction_id = prediction_id
        self.fan_id = fan_id
        self.match_id = match_id
        self.predicted_home = predicted_home
        self.predicted_away = predicted_away
        self.points_awarded = points_awarded

    @property
    def predicted_home(self) -> int:
        return self._predicted_home

    @predicted_home.setter
    def predicted_home(self, value: int) -> None:
        if value < 0:
            raise ValueError("Predicted home score cannot be negative.")
        self._predicted_home = value   

    @property
    def predicted_away(self) -> int:
        return self._predicted_away

    @predicted_away.setter
    def predicted_away(self, value: int) -> None:
        if value < 0:
            raise ValueError("Predictd away score connot be negative.")
        self._predicted_away = value

    def calculate_points(self, match) -> int:
        if match.status != "FT" or match.home_score is None or match.away_score is None:
            return 0

        if self.predicted_home == match.home_score and self.predicted_away == match.away_score:
            self.points_awarded = 3
        elif(
            (self.predicted_home > self.predicted_away and match.home_score > match.away_score)
            or (self.predicted_home < self.predicted_away and match.home_score < match.away_score)
            or (self.predicted_home == self.predicted_away and match.home_score == match.away_score)
        ):
            self.points_awarded = 1
        else:
            self.points_awarded = 0

        return self.points_awarded

    def to_dict(self) -> dict:
        return {
            "prediction_id": self.prediction_id,
            "fan_id": self.fan_id,
            "match_id": self.match_id,
            "predicted_home": self.predicted_home,
            "predicted_away": self.predicted_away,
            "points_awarded": self.points_awarded,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Prediction":
        return cls(
            prediction_id=data["prediction_id"],
            fan_id=data["fan_id"],
            match_id=data["match_id"],
            predicted_home=data["predicted_home"],
            predicted_away=data["predicted_away"],
            points_awarded=data.get("points_awarded", 0),
        )