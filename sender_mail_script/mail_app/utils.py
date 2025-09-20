import logging

from django.conf import settings
from django.template.loader import render_to_string
from django.core.mail import send_mail

logger = logging.getLogger(__name__)

def send_email_whith_html_body( subjet : str, receivers:list, template: str, context:dict):
    """this fonction help to send a customize mail"""
    try:
        messages = render_to_string(template, context)

        send_mail(
            subject=subjet,
            message=messages,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=receivers,
            fail_silently=False,
            html_message=messages
            )
        return True
    except Exception as e:
            logger.error(e)
            return False

