from django.core.management.base import BaseCommand
from employees.models import Employee
from core.elastic import index_document

class Command(BaseCommand):
    help = 'Reindex employees into Elasticsearch'

    def handle(self, *args, **options):
        count = 0
        for emp in Employee.objects.all():
            doc = {
                'employee_id': emp.employee_id,
                'name': f"{emp.first_name} {emp.last_name}",
                'email': emp.email,
                'department': emp.department.name if emp.department else None,
            }
            index_document('employees', str(emp.id), doc)
            count += 1
        self.stdout.write(self.style.SUCCESS(f'Reindexed {count} employees'))
