from celery import shared_task
from decimal import Decimal
from employees.models import Employee
from .models import Payroll

@shared_task
def generate_monthly_payroll(month: int, year: int):
    employees = Employee.objects.filter(is_active=True)
    created_ids = []
    for emp in employees:
        basic = Decimal('20000.00')  # in real app read from salary config
        hra = (basic * Decimal('0.20'))
        net = basic + hra
        payroll, created = Payroll.objects.get_or_create(
            employee=emp, month=month, year=year,
            defaults={'basic': basic, 'hra': hra, 'allowances': Decimal('0'), 'deductions': Decimal('0'), 'net_pay': net}
        )
        if created:
            created_ids.append(payroll.id)
    return created_ids
