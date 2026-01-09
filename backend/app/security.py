from __future__ import annotations

from datetime import timedelta

from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from passlib.context import CryptContext

from .config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, password_hash: str) -> bool:
    return pwd_context.verify(plain_password, password_hash)


_serializer = URLSafeTimedSerializer(settings.secret_key, salt="bbp-reset")


def make_password_reset_token(user_id: int) -> str:
    return _serializer.dumps({"user_id": user_id})


def read_password_reset_token(token: str, max_age: timedelta = timedelta(hours=2)) -> int | None:
    try:
        data = _serializer.loads(token, max_age=int(max_age.total_seconds()))
        return int(data["user_id"])
    except (SignatureExpired, BadSignature, KeyError, ValueError, TypeError):
        return None

