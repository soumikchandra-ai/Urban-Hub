"""Constraint tests. Needs a migrated database; all changes are rolled back."""
import uuid

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database.connection import engine
from app.models import Serviceman, User, UserRole


@pytest.fixture
def session():
    with engine.connect() as connection:
        transaction = connection.begin()
        with Session(bind=connection) as db:
            yield db
        transaction.rollback()


def make_user(email: str) -> User:
    return User(
        email=email,
        password_hash="test-only-not-a-real-hash",
        full_name="Test User",
        role=UserRole.SERVICEMAN,
    )


def test_duplicate_email_rejected(session):
    email = f"{uuid.uuid4().hex}@example.com"
    session.add(make_user(email))
    session.flush()
    session.add(make_user(email))
    with pytest.raises(IntegrityError):
        session.flush()


def test_negative_experience_rejected(session):
    user = make_user(f"{uuid.uuid4().hex}@example.com")
    session.add(Serviceman(user=user, experience_years=-1))
    with pytest.raises(IntegrityError):
        session.flush()