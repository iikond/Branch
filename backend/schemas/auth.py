import re

from pydantic import BaseModel, Field, EmailStr, field_validator


class LoginRequest(BaseModel):
    username: str = Field(min_length=3, max_length=32)
    password: str = Field(min_length=1, max_length=256)


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=32)
    display_name: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=12, max_length=256)
    email: EmailStr

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:
        value = value.strip().lower().replace(" ", "-")

        if not re.fullmatch(r"[a-z0-9-]+", value):
            raise ValueError("Недопустимые символы в никнейме")

        if value.startswith("-") or value.endswith("-") or "--" in value:
            raise ValueError("Некорректное использование дефисов")

        return value

    @field_validator("display_name")
    @classmethod
    def validate_display_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Имя не может быть пустым")

        return value

    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: EmailStr) -> str:
        return str(value).lower()