class Match:                                   # Reps a football fixture belonging to a league and tracked by fans
    VALID_STATUSES = {"NS", "LIVE", "FT"}

    def __init__(
            self,
            match_id: str,
            home_team: str,
            away_team: str,
            kickoff: str,
            league=None,
            status: str = "NS",
            home_score: int | None = None,
            away_score: int | None = None,
            league_id: str | None = None,
    ):
        self._match_id = str(match_id).strip()
        if not self._match_id:
            raise ValueError("Match ID connot be empty.")

        self.home_team = home_team
        self.away_team = away_team
        self.kickoff = kickoff
        self.status = status

        self._home_score = None
        self._away_score = None
        if home_score is not None or away_score is not None:
            self._set_scores(home_score, away_score)

        self._league = None
        self._league_id = str(league_id).strip() if league_id else None
        if league is not None:
            self.league = league

        self._predictions = []    # one to many: match -> prediction
        self._watchers = []       #many to many: match <-> fan

    def _set_scores(self, home_score: int, away_score: int) -> None:
        if (
            isinstance(home_score, bool)
            or isinstance(away_score, bool)
            or not isinstance(home_score, int)
            or not isinstance(away_score, int)
        ):
            raise ValueError("Scores must be whole intergers.")
        if home_score < 0 or away_score < 0:
            raise ValueError("Scores cannot be negative.")
        self._home_score = home_score
        self._away_score = away_score


    @property
    def match_id(self) -> str:
        return self._match_id

    @property
    def home_team(self) -> str:
        return self._home_team

    @home_team.setter
    def home_team(self, value: str) -> None:
        cleaned = str(value).strip()
        if len(cleaned) < 2:
            raise ValueError("Home team name must be at least 2 characters long.")
        if hasattr(self, "_away_team") and cleaned.lower() == self._away_team.lower():
            raise ValueError("Home team and away team cannot be the same.")
        self._home_team = cleaned

    @property
    def away_team(self) -> str:
        return self._away_team

    @away_team.setter
    def away_team(self, value: str) -> None:
        cleaned = str(value).strip()
        if len(cleaned) < 2:
            raise ValueError("Away team name must be at least 2 characters long.")
        if hasattr(self, "_home_team") and cleaned.lower() == self._home_team.lower():
            raise ValueError("Home team and away team cannot be the same.")
        self._away_team = cleaned

    @property
    def kickoff(self) -> str:
        return self._kickoff

    @kickoff.setter
    def kickoff(self, value: str) -> None:
        cleaned = str(value).strip()
        if not cleaned:
            raise ValueError("Kickoff time cannot be empty.")
        self._kickoff = cleaned

    @property
    def status(self) -> str:
        return self._status
    
    @status.setter
    def status(self, value: str) -> None:
        cleaned = str(value).strip().upper()
        if cleaned not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status '{value}'. Must be one of {sorted(self.VALID_STATUSES)}.")
        self._status = cleaned

    @property
    def home_score(self) -> int | None:
        return self._home_score

    @property
    def away_score(self) -> int | None:
        return self._away_score

    @property
    def scoreline(self) -> str:
        if self._home_score is None or self._away_score is None:
            return "vs"
        return f"{self._home_score} - {self._away_score}"

    @property
    def league(self):
        return self._league

    @league.setter
    def league(self, value) -> None:
        self._league = value
        if value is not None:
            self._league_id = value.league_id
            if self not in value.matches:
                value.add_match(self)

    @property
    def league_id(self) -> str | None:
        return self._league.league_id if self._league is not None else self._league_id

    @property
    def predictions(self) -> list:
        return list(self._predictions)

    @property
    def watchers(self) -> list:
        return list(self._watchers)

    def add_watcher(self, fan) -> None:
        if fan not in self._watchers:
            self._watchers.append(fan)

    def remove_watcher(self, fan) -> None:
        if fan in self._watchers:
            self._watchers.remove(fan)

    def add_prediction(self, prediction) -> None:
        if prediction not in self._predictions:
            self._predictions.append(prediction)

    def remove_prediction(self, prdeiction_id: str) -> bool:
        for pred in self._predictions:
            if pred.prediction_id == prdeiction_id:
                self._predictions.remove(pred)
                return True
        return False

    def record_result(self, home_score: int, away_score: int) -> None:
        self._set_scores(home_score, away_score)
        self._status = "FT"
        for pred in self._predictions:
            pred.evaluate()

    def to_dict(self) -> dict:
        return{
            "match_id": self.match_id,
            "league_id": self.league_id,
            "home_team": self.home_team,
            "away_team": self.away_team,
            "kickoff": self.kickoff,
            "status": self.status,
            "home_score": self.home_score,
            "away_score": self.away_score,
            "watcher_ids": [fan.user_id for fan in self._watchers]
        }

    @classmethod
    def from_dict(cls, data: dict, league=None) -> "Match":
        return cls(
            match_id=data["match_id"],
            home_team=data["home_team"],
            away_team=data["away_team"],
            kickoff=data["kickoff"],
            league=league,
            status=data.get("status", "NS"),
            home_score=data.get("home_score"),
            away_score=data.get("away_score"),
            league_id=data.get("league_id"),
        )
    
    def __repr__(self) -> str:
        return f"<Match id={self.match_id} {self.home_team} {self.scoreline} {self.away_team} ({self.status})>"