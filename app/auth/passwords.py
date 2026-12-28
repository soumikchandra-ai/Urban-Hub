"""Password hashing with Argon2. Plain passwords are never stored."""
from argon2 import PasswordHasher

_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    return _hasher.hash(password)