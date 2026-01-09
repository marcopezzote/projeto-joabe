from __future__ import annotations

from fastapi import APIRouter, Depends, Form, Request
from sqlalchemy.orm import Session

from ..audit import log_action
from ..config import settings
from ..db import get_db
from ..emailer import send_email
from ..models import User
from ..security import (
    hash_password,
    make_password_reset_token,
    read_password_reset_token,
    verify_password,
)
from ..web import flash, redirect, render

router = APIRouter()


@router.get("/login")
def login_page(request: Request):
    return render(request, "auth/login.html", {"title": "Login"})


@router.post("/login")
def login(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email.lower().strip()).first()
    if not user or not user.is_active or not verify_password(password, user.password_hash):
        flash(request, "E-mail ou senha inválidos.", "danger")
        return redirect("/login")

    request.session["user_id"] = user.id
    log_action(db, request=request, user=user, action="auth.login")
    flash(request, "Login realizado com sucesso.", "success")
    return redirect("/")


@router.post("/logout")
def logout(request: Request, db: Session = Depends(get_db)):
    user_id = request.session.get("user_id")
    request.session.clear()
    if user_id:
        user = db.get(User, int(user_id))
        log_action(db, request=request, user=user, action="auth.logout")
    return redirect("/login")


@router.get("/senha/esqueci")
def forgot_password_page(request: Request):
    return render(request, "auth/forgot.html", {"title": "Recuperar senha"})


@router.post("/senha/esqueci")
def forgot_password(
    request: Request,
    email: str = Form(...),
    db: Session = Depends(get_db),
):
    email_norm = email.lower().strip()
    user = db.query(User).filter(User.email == email_norm).first()
    # Não revelar existência do usuário
    if user and user.is_active:
        token = make_password_reset_token(user.id)
        url = f"{settings.base_url}/senha/resetar?token={token}"
        send_email(
            [user.email],
            "Recuperação de senha - Plataforma BBP",
            "\n".join(
                [
                    f"Olá, {user.full_name}.",
                    "",
                    "Você solicitou a recuperação de senha.",
                    f"Use o link abaixo (válido por 2 horas):",
                    url,
                    "",
                    "Se você não solicitou, ignore este e-mail.",
                ]
            ),
        )
        log_action(db, request=request, user=user, action="auth.password_reset.requested")

    flash(request, "Se o e-mail existir, enviaremos um link de recuperação.", "info")
    return redirect("/login")


@router.get("/senha/resetar")
def reset_password_page(request: Request, token: str):
    user_id = read_password_reset_token(token)
    if not user_id:
        flash(request, "Token inválido ou expirado.", "danger")
        return redirect("/login")
    return render(request, "auth/reset.html", {"title": "Resetar senha", "token": token})


@router.post("/senha/resetar")
def reset_password(
    request: Request,
    token: str = Form(...),
    password: str = Form(...),
    password_confirm: str = Form(...),
    db: Session = Depends(get_db),
):
    user_id = read_password_reset_token(token)
    if not user_id:
        flash(request, "Token inválido ou expirado.", "danger")
        return redirect("/login")
    if password != password_confirm:
        flash(request, "As senhas não coincidem.", "danger")
        return redirect(f"/senha/resetar?token={token}")

    user = db.get(User, int(user_id))
    if not user or not user.is_active:
        flash(request, "Usuário inválido.", "danger")
        return redirect("/login")

    user.password_hash = hash_password(password)
    log_action(db, request=request, user=user, action="auth.password_reset.completed")
    flash(request, "Senha atualizada. Faça login.", "success")
    return redirect("/login")

