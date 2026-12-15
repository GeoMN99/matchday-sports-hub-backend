class League:
    """  Reps Football competiton containing multiples fixtures """

    def __init__(self, league_id: str, name: str, country: str):
        self._league_id = str(league_id).strip()
        if not self._league_id:
            raise ValueError("League ID cannot be empty.")
        self.name = name
        self.country = country
        self._matches = [] # One to many- league -> match

    @property
    def league_id(self) -> str:
        return self._league_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        cleaned = str(value).strip()
        if len(cleaned) < 2:
            raise ValueError("League name must be at least 2 characters long.")
        self._name = cleaned

    @property
    def country(self) -> str:
        return self._country

    @country.setter
    def country(self, value: str) -> None:
        cleaned = str(value).strip()
        if not cleaned:
            raise ValueError("Country cannot be empty.")
        self._country = cleaned

    @property
    def matches(self) -> list:
        return list(self._matches)

    """ Linking a match to league (one to many)"""
    def add_match(self, match) -> None:
        if match not in self._matches:
            self._matches.append(match)
        if getattr(match, "league", None) is not self:
            match.league = self

    def remove_match(self, match_id: str) -> bool:
        for match in self._matches:
            if match.match_id == match_id:
                self._matches.remove(match)
                return True
        return False

    """ Builds league table from all finished (FT) matches. """
    def calculate_standings(self) -> list[dict]:
        table = {}

        def ensure_team(team_name: str) -> dict:
            if team_name not in table:
                table[team_name] = {
                    "team": team_name,
                    "played": 0,
                    "won": 0,
                    "draw": 0,
                    "loss": 0,
                    "gf": 0,
                    "ga": 0,
                    "gd": 0,
                    "points": 0,
                }
            return table[team_name]

        for match in self._matches:
            ensure_team(match.home_team)
            ensure_team(match.away_team)

            if match.status != "FT" or match.home_score is None or match.away_score is None:
                continue

            home = table[match.home_team]
            away = table[match.away_team]

            home["played"] += 1
            away["played"] += 1
            home["gf"] += match.home_score
            home["ga"] += match.away_score
            away["gf"] += match.away_score
            away["ga"] += match.home_score

            if match.home_score > match.away_score:
                home["won"] += 1
                home["points"] += 3
                home["loss"] += 1
            elif match.home_score < match.away_score:
                away["won"] += 1
                away["points"] += 3
                away["loss"] += 1
            else:
                home["draw"] += 1
                away["draw"] += 1
                home["points"] += 1
                away["points"] += 1

        for row in table.values():
            row["gd"] = row["gf"] - row["ga"]

        sorted_rows = sorted(
            table.values(),
            key=lambda r: (-r["points"], -r["gd"], -r["gf"], r["team"]),
        )
        for index, row in enumerate(sorted_rows, start=1):
            row["rank"] = index

        return sorted_rows

    def to_dict(self) -> dict:
        return{
            "league_id": self.league_id,
            "name": self.name,
            "country": self.country,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "League":
        return cls(
            league_id=data["league_id"],
            name=data["name"],
            country=data["country"],
        )

    def __repr__(self) -> str:
        return f"<League id={self.league_id} name={self.name!r}>"