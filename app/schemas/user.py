"""Validation rules for registration input and safe output."""
from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr, field_validator


class CustomerCreate(BaseModel):
    # extra="forbid" rejects attempts to send fields such as role.
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr = Field(max_length=254)
    phone: str = Field(pattern=r"^\+?[0-9]{10,15}$")
    password: SecretStr = Field(min_length=8, max_length=128)

    @field_validator("email")
    @classmethod
    def lowercase_email(cls, value: str) -> str:
        return value.lower()


class ServicemanCreate(CustomerCreate):
    experience_years: int = Field(ge=0, le=60)
    service_area: str = Field(min_length=2, max_length=150)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    role: str