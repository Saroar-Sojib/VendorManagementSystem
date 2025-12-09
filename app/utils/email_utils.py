from pydantic import EmailStr
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig

from app.core.config import settings

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_FROM_NAME=settings.MAIL_FROM_NAME,
    MAIL_STARTTLS=settings.MAIL_STARTTLS,
    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,
    USE_CREDENTIALS=settings.USE_CREDENTIALS,
)


async def send_onboarding_mail(
        email_to: EmailStr,
        candidate_name: str,
        onboarding_link: str
):
    subject = "Complete Your Employee Onboarding Form"
    body = f"""
    Dear {candidate_name},

    Welcome to USB Air!

    Please complete your onboarding form by visiting the link below:
    {onboarding_link}

    This link will expire soon, so please complete the form as soon as possible.

    Best regards,  
    ERP Notification Team
    """

    message = MessageSchema(
        subject=subject,
        recipients=[email_to],
        body=body,
        subtype="plain"
    )

    fm = FastMail(conf)
    await fm.send_message(message)