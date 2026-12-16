import re


class User:
    EMAIL_PATTERN = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    def __init__(self, user_id: str, username: str, email: str):
        self.user_id = user_id
        self.username = username
        self.email = email

    @property
    def username(self) -> str:
        return self._username

    @username.setter
    def username(self, value: str) -> None:
        if len(value.strip()) < 2:
            raise ValueError("Username must be least 2 characters.")
        self._username = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter   
    def email(self, value: str) -> None:
        cleaned = value.strip().lower()
        if not re.match(self.EMAIL_PATTERN, cleaned):
            raise ValueError("Please enter a valid email address.")
        self._email = cleaned

    def get_role(self) -> str:
        return "user"

    def to_dict(self) -> dict:
        return{
            "user_id": self.user_id,
            "role": self.get_role(),
            "username": self.username,
            "email": self.email,
        }
    