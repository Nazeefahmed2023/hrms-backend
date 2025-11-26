from celery import shared_task
from django.core.mail import send_mail
from core.kafka_producer import send_event
from .models import Notification

@shared_task
def create_notification_and_send_email(user_id, title, body, email):
    Notification.objects.create(user_id=user_id, title=title, body=body)
    send_mail(title, body, 'hr@company.com', [email], fail_silently=False)
    send_event('hrms-events', {'type': 'notification_created', 'user_id': user_id})
