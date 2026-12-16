""" Class linking a fan's predicted scorline to a match. """

class Prediction:

    def __init__(
        self,
        prediction_id: str,
        predicted_home: int,
        predicted_away: int,
        fan=None,
        match=None,
        fan_id: str | None = None,
        match_id: str | None = None,
        points_awarded: int = 0,
        evaluated: bool = False,
    ):
        self._prediction_id = str(prediction_id).strip()
        if not self._prediction_id:
            raise ValueError("Prediction ID cannot be empty.")

        self._points_awarded = int(points_awarded)
        self._evaluated = bool(evaluated)

        self.predicted_home = predicted_home
        self.predicted_away = predicted_away

        self._fan = None
        self._fan_id = str(fan_id).strip() if fan_id else None