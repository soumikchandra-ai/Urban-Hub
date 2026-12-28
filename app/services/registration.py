
"""Creates an account and its profile in one transaction."""

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.auth.passwords import hash_password
from app.database.connection import SessionLocal
from app.models import Customer, Serviceman, User, UserRole
from app.schemas.user import CustomerCreate, ServicemanCreate


class EmailAlreadyRegistered(Exception):
    pass


def register(
    session: Session,
    data: CustomerCreate | ServicemanCreate
) -> User:

    is_serviceman = isinstance(data, ServicemanCreate)

    user = User(
        full_name=data.full_name,
        email=data.email,
        phone=data.phone,
        password_hash=hash_password(
            data.password.get_secret_value()
        ),
        role=(
            UserRole.SERVICEMAN
            if is_serviceman
            else UserRole.CUSTOMER
        ),
    )

    if is_serviceman:
        user.serviceman = Serviceman(
            experience_years=data.experience_years,
            service_area=data.service_area,
        )
    else:
        user.customer = Customer()

    session.add(user)

    try:
        session.commit()

    except IntegrityError as error:
        session.rollback()

        if error.orig.diag.constraint_name == "uq_users_email":
            raise EmailAlreadyRegistered from error

        raise

    return user


def register_in_new_session(
    data: CustomerCreate | ServicemanCreate
) -> User:

    """Creates an account using a new database session."""

    with SessionLocal() as session:
        return register(session, data)
