from __future__ import annotations

from fastapi import Request
from sqlalchemy.orm import Session

from .models import ActionLog, User


def log_action(
    db: Session,
    *,
    request: Request | None,
    user: User | None,
    action: str,
    entity: str | None = None,
    entity_id: str | None = None,
) -> None:
    ip = None
    ua = None
    if request is not None:
        ip = request.client.host if request.client else None
        ua = request.headers.get("user-agent")
    db.add(
        ActionLog(
            user_id=user.id if user else None,
            action=action,
            entity=entity,
            entity_id=entity_id,
            ip=ip,
            user_agent=ua,
        )
    )

