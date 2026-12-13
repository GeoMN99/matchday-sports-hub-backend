import re

class User:
    EMAIL_PATTERN = re.compile(r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,6}$")

    def __init__(self, user_id: str, username: str, email: str):
        self._user_id = str(user_id).strip()
        if not self._user_id:
            raise ValueError("User ID cannot be empty.")
        self.username = username
        self.email = email

    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, value: str) -> None:
        cleaned = str(value).strip()
        if len(cleaned) < 2:
            raise ValueError("Username must be at least 2 characters long.")
        self._username = cleaned

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        cleaned = str(value).strip().lower()
        if not self.EMAIL_PATTERN.match(cleaned):
            raise ValueError(f"Invalid email format: {value}")
        self._email = cleaned

    def get_role(self) -> str:
        return "user"

    def to_dict(self) -> dict:
        return {
            "user_id": self.user_id,
            "role": self.get_role(),
            "username": self.username,
            "email": self.email,
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} id={self.user_id} username={self.username!r}>"