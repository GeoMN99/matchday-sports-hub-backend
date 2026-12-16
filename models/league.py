class League:
    def __init__(self, league_id: str, name: str, country: str):
        self.league_id = league_id
        self.name = name
        self.country = country
        self.matches = []                 # one to many: one league has many matches

    def add_match(self, match) -> None:
        if not match in self.matches:
            self.matches.append(match)

    def get_standings(self) -> list[dict]:
        table = {}

        for match in self.matches:
            for team in (match.home_team, match.away_team):
                if team not in table:
                    table[team] = {"team": team, "played": 0, "won": 0, "draw": 0, "loss": 0, "gd": 0, "points": 0}

            if match.status != "FT":
                continue

            home = table[match.home_team]
            away = table[match.away_team]
            home["played"] += 1
            away["played"] += 1
            home["gd"] += match.home_score - match.away_score
            away["gd"] += match.away_score - match.home_score

            if match.home_score > match.away_score:
                home["won"] += 1
                home["points"] += 3
                away["loss"] += 1
            elif match.away_score > match.home_score:
                away["won"] += 1
                away["points"] += 3
                home["loss"] += 1
            else:
                home["draw"] += 1
                away["draw"] += 1
                home["points"] += 1
                away["points"] += 1

        return sorted(table.values(), key=lambda row: (row["points"], row["gd"]), reverse=True)

    def to_dict(self) -> dict:
        return {"league_id": self.league_id, "name": self.name, "country":self.country}

    @classmethod
    def from_dict(cls, data: dict) -> "League":
        return cls(data["league_id"], data["name"], data["country"])