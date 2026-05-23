import os
from datetime import date
import resend
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

resend.api_key = os.getenv("RESEND_API_KEY")


def send_newsletter(html_content, recipient=None, subject=None):
    """Send the newsletter via Resend."""
    if recipient is None:
        recipient = os.getenv("RECIPIENT_EMAIL", "hi@harshith.com")

    if subject is None:
        subject = f"⚡ Top 5 AI Finance Tools — {date.today().strftime('%b %d, %Y')}"

    params = {
        "from": "AI Finance Newsletter <onboarding@resend.dev>",
        "to": [recipient],
        "subject": subject,
        "html": html_content,
    }

    response = resend.Emails.send(params)
    print(f"Newsletter sent to {recipient} (ID: {response['id']})")
    return response
