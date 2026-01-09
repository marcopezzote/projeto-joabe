from __future__ import annotations

import os
from dataclasses import dataclass


def _get_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass(frozen=True)
class Settings:
    # Core
    env: str = os.getenv("ENV", "dev")
    secret_key: str = os.getenv("SECRET_KEY", "dev-secret-change-me")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000")

    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./bbp.db")

    # Email
    smtp_host: str | None = os.getenv("SMTP_HOST")
    smtp_port: int = int(os.getenv("SMTP_PORT", "587"))
    smtp_user: str | None = os.getenv("SMTP_USER")
    smtp_password: str | None = os.getenv("SMTP_PASSWORD")
    smtp_use_tls: bool = _get_bool("SMTP_USE_TLS", True)
    mail_from: str = os.getenv("MAIL_FROM", "no-reply@brinn.local")
    proposal_notify_to: str = os.getenv(
        "PROPOSAL_NOTIFY_TO",
        "fellipe@brinnconsulting.com.br,ramon@brinnconsulting.com.br",
    )

    # Security
    session_cookie: str = os.getenv("SESSION_COOKIE", "bbp_session")
    session_https_only: bool = _get_bool("SESSION_HTTPS_ONLY", False)


settings = Settings()

