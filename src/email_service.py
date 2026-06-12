import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from agents import function_tool

load_dotenv()


@function_tool
def send_email(subject: str, body: str) -> None:
    """
    Send an HTML email using Gmail SMTP.
    """

    sender = os.getenv("EMAIL_SENDER")
    receiver = os.getenv("EMAIL_RECEIVER")
    app_password = os.getenv("EMAIL_APP_PASSWORD")

    if not sender or not receiver or not app_password:
        raise ValueError(
            "Email credentials are missing from environment variables."
        )

    message = MIMEMultipart()

    message["From"] = sender
    message["To"] = receiver
    message["Subject"] = subject

    message.attach(MIMEText(body, "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, app_password)
        server.send_message(message)

    print("Email sent successfully.")