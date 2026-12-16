# Reps a football fixture belonging to a league and tracked by fans

class Match:
    VALID_STATUSES = ("NS", "LIVE", "FT")

    def __init__(
        self,
        match_id: str,
        league_id: str,
        home_team: str,
        away_team: str,
        kickoff: str,
        status: str = "NS",
        home_score: int | None = None,
        away_score: int | None = None,
    ):
        self.match_id = match_id
        self.league_id = league_id
        self.home_team = home_team
        self.away_team = away_team
        self.kickoff = kickoff
        self.status = status
        self.home_score = home_score
        self.away_score = away_score
        self.predictions = []

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        cleaned = value.strip().upper()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")
        self._status = cleaned

    def add_prediction(self, prediction) -> None:
        if prediction not in self.predictions:
            self.predictions.append(prediction)
    
    def set_result(self, home_score: int, away_score: int) -> None:
        if home_score < 0 or away_score < 0:
            raise ValueError("Scores cannot be negative.")
        self.home_score = home_score
        self.away_score = away_score
        self.status = "FT"
        for prediction in self.predictions:
            prediction.calculate_points(self)

    def to_dict(self) -> dict:
        return {
            "match_id": self.match_id,
            "league_id": self.league_id,
            "home_team": self.home_team,
            "away_team": self.away_team,
            "kickoff": self.kickoff,
            "status": self.status,
            "home_score": self.home_score,
            "away-score": self.away_score,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Match":
        return cls(
            match_id=data["match_id"],
            league_id=data["league_id"],
            home_team=data["home_team"],
            away_team=data["away_team"],
            kickoff=data["kickoff"],
            status=data.get("status", "NS"),
            home_score=data.get("home_score"),
            away_score=data.get("away_score"),
        )