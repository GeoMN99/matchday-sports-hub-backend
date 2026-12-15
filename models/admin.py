from models.user import User

class Admin(User):

    def __init__(
        self,
        user_id: str,
        username: str,
        email: str,
        department: str = "Match Operations",
    ):
        super().__init__(user_id, username, email)
        self.department = department
        self._managed_leagues = []

    @property
    def department(self) -> str:
        return self._department

    @department.setter
    def department(self, value: str) -> None:
        cleaned = str(value).strip()
        if not cleaned:
            raise ValueError("Department cannot be empty.")
        self._department = cleaned

    @property
    def managed_leagues(self) -> list:
        return list(self._managed_leagues)

    def get_role(self) -> str:
        return "admin"

    def assign_league(self, league) -> None:
        if league not in self._managed_leagues:
            self._managed_leagues.append(league)

    def record_match_result(self, match, home_score: int, away_score: int) -> None:
        match.record_result(home_score, away_score)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({"department": self.department})
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Admin":
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            email=data["email"],
            department=data.get("department", "Match Operations")
        )