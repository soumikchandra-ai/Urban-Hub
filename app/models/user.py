"""Login accounts and role-specific profiles."""
from enum import StrEnum

from sqlalchemy import CheckConstraint, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class UserRole(StrEnum):
    CUSTOMER = "customer"
    SERVICEMAN = "serviceman"
    ADMIN = "admin"


class User(TimestampMixin, Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("email = lower(email)", name="email_lowercase"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(100))
    phone: Mapped[str | None] = mapped_column(String(20))
    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, name="user_role"), index=True
    )
    is_active: Mapped[bool] = mapped_column(default=True, server_default="true")

    customer: Mapped["Customer | None"] = relationship(back_populates="user")
    serviceman: Mapped["Serviceman | None"] = relationship(back_populates="user")


class Customer(TimestampMixin, Base):
    __tablename__ = "customers"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), primary_key=True
    )
    user: Mapped[User] = relationship(back_populates="customer")


class Serviceman(TimestampMixin, Base):
    __tablename__ = "servicemen"
    __table_args__ = (
        CheckConstraint("experience_years >= 0", name="experience_not_negative"),
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"), primary_key=True
    )
    experience_years: Mapped[int] = mapped_column(default=0, server_default="0")
    service_area: Mapped[str | None] = mapped_column(String(150))
    is_verified: Mapped[bool] = mapped_column(default=False, server_default="false")
    user: Mapped[User] = relationship(back_populates="serviceman")