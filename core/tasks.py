from celery import shared_task
from django.core.mail import send_mail
from core.kafka_producer import send_event

@shared_task
def send_notification_email(subject: str, message: str, to_email: str):
    send_mail(subject, message, 'hr@company.com', [to_email], fail_silently=False)
    send_event('hrms-events', {'type': 'email_sent', 'to': to_email, 'subject': subject})
