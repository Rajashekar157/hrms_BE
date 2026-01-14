import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import List, Optional

from core.config import (
    SMTP_HOST,
    SMTP_PORT,
    EMAIL_USERNAME,
    EMAIL_PASSWORD,
    EMAIL_FROM
)


def send_email(
    email_to: List[str],
    subject: str,
    body_html: str,
    cc: Optional[List[str]] = None,
    bcc: Optional[List[str]] = None,
):
    try:
        # Create message
        msg = MIMEMultipart()
        msg["From"] = EMAIL_FROM
        msg["To"] = ", ".join(email_to)
        msg["Subject"] = subject

        if cc:
            msg["Cc"] = ", ".join(cc)

        # Add HTML body
        msg.attach(MIMEText(body_html, "html"))

        # Combine all recipients
        recipients = email_to
        if cc:
            recipients += cc
        if bcc:
            recipients += bcc

        # SMTP connection
        server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_USERNAME, EMAIL_PASSWORD)

        server.sendmail(EMAIL_FROM, recipients, msg.as_string())
        server.quit()

        return {
            "status": "success",
            "message": "Email sent successfully"
        }

    except Exception as e:
        return {
            "status": "failed",
            "message": "Unable to send email",
            "error": str(e)
        }
