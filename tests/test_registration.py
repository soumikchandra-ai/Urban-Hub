"""Registration tests. Needs a migrated database; all changes are rolled back."""
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import engine, get_session
from app.main import app
from app.models import User


@pytest.fixture
def db():
    with engine.connect() as connection:
        transaction = connection.begin()
        # The app's commit() only releases a savepoint inside this transaction.
        with Session(
            bind=connection, join_transaction_mode="create_savepoint"
        ) as session:
            app.dependency_overrides[get_session] = lambda: session
            yield session
            app.dependency_overrides.clear()
        transaction.rollback()


def payload(**changes) -> dict:
    data = {
        "full_name": "Asha Roy",
        "email": f"{uuid.uuid4().hex}@example.com",
        "phone": "9876543210",
        "password": "correct-horse-battery",
    }
    return data | changes


def test_customer_registration_hashes_password(db):
    body = payload()
    with TestClient(app) as client:
        response = client.post("/api/register/customer", json=body)
        assert response.status_code == 201
        assert "password" not in response.text
        repeat = body | {"email": body["email"].upper()}
        assert client.post("/api/register/customer", json=repeat).status_code == 409
    user = db.scalar(select(User).where(User.email == body["email"]))
    assert user.password_hash.startswith("$argon2")
    assert user.customer is not None


def test_serviceman_starts_unverified(db):
    body = payload(experience_years=3, service_area="City Centre")
    with TestClient(app) as client:
        response = client.post("/api/register/serviceman", json=body)
    assert response.status_code == 201
    user = db.scalar(select(User).where(User.email == body["email"]))
    assert user.serviceman.is_verified is False


@pytest.mark.parametrize("bad", [{"password": "short"}, {"role": "admin"}])
def test_invalid_input_rejected(db, bad):
    with TestClient(app) as client:
        response = client.post("/api/register/customer", json=payload(**bad))
    assert response.status_code == 422