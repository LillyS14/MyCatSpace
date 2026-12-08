import logging

from django.conf import settings
from django.template.loader import render_to_string
from mailjet_rest import Client

logger = logging.getLogger(__name__)


def send_welcome_email(email, username):
    mailjet = Client(auth=(settings.MAILJET_API_KEY, settings.MAILJET_SECRET_KEY), version="v3.1")
    html_content = render_to_string("registration/welcome_email.html", {"username": username})

    data = {
        "Messages": [
            {
                "From": {
                    "Email": settings.MAILJET_EMAIL,
                    "Name": "CatSpace"
                },
                "To": [
                    {
                        "Email": email,
                        "Name": username
                    },
                ],
                "Subject": "Welcome to CatSpace!",
                "TextPart": "Your profile has been created successfully. Enjoy browsing through our website. "
                            "We cannot wait to meet you and share our cat love! If you have any questions, "
                            "please do not hesitate to contact us. Have a PURRfect day! Sincerely, The CatSpace Team",
                "HTMLPart": html_content
            }
        ]
    }

    try:
        result = mailjet.send.create(data=data)
    except Exception:
        logger.exception("Welcome email could not be sent to %s", email)
    else:
        if result.status_code != 200:
            logger.warning("Welcome email failed: %s %s", result.status_code, result.json())
