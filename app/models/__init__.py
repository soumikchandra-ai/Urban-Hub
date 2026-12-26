"""Import every model here so Alembic can find it."""
from app.models.base import Base
from app.models.user import Customer, Serviceman, User, UserRole

__all__ = ["Base", "Customer", "Serviceman", "User", "UserRole"]