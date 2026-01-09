from __future__ import annotations

from fastapi import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates


templates = Jinja2Templates(directory="backend/app/templates")


def flash(request: Request, message: str, category: str = "info") -> None:
    request.session.setdefault("_flash", []).append({"message": message, "category": category})


def pop_flashes(request: Request) -> list[dict]:
    return request.session.pop("_flash", [])


def render(request: Request, template_name: str, context: dict | None = None) -> HTMLResponse:
    ctx = {"request": request, "flashes": pop_flashes(request)}
    if context:
        ctx.update(context)
    return templates.TemplateResponse(template_name, ctx)


def redirect(url: str) -> RedirectResponse:
    return RedirectResponse(url=url, status_code=303)

