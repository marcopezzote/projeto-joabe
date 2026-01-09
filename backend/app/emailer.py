from __future__ import annotations

import smtplib
from email.message import EmailMessage

from .config import settings


def _split_recipients(raw: str) -> list[str]:
    return [p.strip() for p in raw.split(",") if p.strip()]


def send_email(to: list[str], subject: str, body: str) -> None:
    """
    Envia e-mail via SMTP se configurado. Em ambiente dev sem SMTP, apenas loga no stdout.
    """
    if not settings.smtp_host:
        print("== EMAIL (dev/no-smtp) ==")
        print("To:", ", ".join(to))
        print("Subject:", subject)
        print(body)
        print("== /EMAIL ==")
        return

    msg = EmailMessage()
    msg["From"] = settings.mail_from
    msg["To"] = ", ".join(to)
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=30) as server:
        if settings.smtp_use_tls:
            server.starttls()
        if settings.smtp_user and settings.smtp_password:
            server.login(settings.smtp_user, settings.smtp_password)
        server.send_message(msg)


def send_proposal_request_notification(
    *,
    bbp_name: str,
    team_name: str | None,
    client_company_name: str,
    client_cnpj: str,
    service_requested: str,
    expected_revenue: str | None,
    opportunity_description: str,
    notes: str | None,
    created_at_iso: str,
) -> None:
    recipients = _split_recipients(settings.proposal_notify_to)
    subject = f"[BBP] Nova solicitação de proposta/contrato - {client_company_name}"
    body = "\n".join(
        [
            "Nova solicitação registrada na Plataforma BBP:",
            "",
            f"BBP: {bbp_name}",
            f"Time: {team_name or '-'}",
            f"Empresa cliente: {client_company_name}",
            f"CNPJ: {client_cnpj}",
            f"Serviço solicitado: {service_requested}",
            f"Expectativa de receita: {expected_revenue or '-'}",
            "",
            "Descrição da oportunidade:",
            opportunity_description,
            "",
            f"Observações: {notes or '-'}",
            f"Data da solicitação: {created_at_iso}",
        ]
    )
    send_email(recipients, subject, body)

