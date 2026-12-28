"""Registration endpoints."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_session
from app.models import User
from app.schemas.user import CustomerCreate, ServicemanCreate, UserOut
from app.services.registration import EmailAlreadyRegistered, register

router = APIRouter(prefix="/api/register", tags=["registration"])


def _create(session: Session, data: CustomerCreate) -> User:
    try:
        return register(session, data)
    except EmailAlreadyRegistered:
        raise HTTPException(409, "This email is already registered") from None


@router.post("/customer", response_model=UserOut, status_code=201)
def register_customer(data: CustomerCreate, session: Session = Depends(get_session)):
    return _create(session, data)


@router.post("/serviceman", response_model=UserOut, status_code=201)
def register_serviceman(
    data: ServicemanCreate, session: Session = Depends(get_session)
):
    return _create(session, data)