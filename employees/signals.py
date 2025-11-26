from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Employee
from core.elastic import index_document, delete_document
from core.kafka_producer import send_event

@receiver(post_save, sender=Employee)
def index_employee(sender, instance, created, **kwargs):
    doc = {
        'employee_id': instance.employee_id,
        'name': f"{instance.first_name} {instance.last_name}",
        'email': instance.email,
        'department': instance.department.name if instance.department else None,
    }
    index_document('employees', str(instance.id), doc)
    send_event('hrms-events', {'type': 'employee_saved', 'id': instance.id})

@receiver(post_delete, sender=Employee)
def delete_employee_index(sender, instance, **kwargs):
    delete_document('employees', str(instance.id))
    send_event('hrms-events', {'type': 'employee_deleted', 'id': instance.id})
