from django.db import models
from employees.models import Employee

class PerformanceReview(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, related_name='reviews_by')
    score = models.IntegerField()
    comments = models.TextField(blank=True)
    created_on = models.DateTimeField(auto_now_add=True)
