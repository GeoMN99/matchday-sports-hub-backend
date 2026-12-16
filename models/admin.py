from models.user import User


class Admin(User):
    def __init__(self, user_id: str, username: str, email: str, department: str = "Operations"):
        super().__init__(user_id, username, email)
        self.department = department

    def get_role(self) -> str:
        return "admin"

    def update_match_score(self, match, home_score: int, away_score: int) ->  None:
        match.set_result(home_score, away_score)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["department"] = self.department
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Admin":
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            email=data["email"],
            department=data.get("department", "Operations"),
        )