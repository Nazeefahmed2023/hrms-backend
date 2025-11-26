from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('HR', 'HR'),
        ('MANAGER', 'Manager'),
        ('EMPLOYEE', 'Employee'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='EMPLOYEE')

    def is_hr(self):
        return self.role == 'HR' or self.role == 'ADMIN'

    def is_manager(self):
        return self.role == 'MANAGER' or self.role == 'ADMIN'
