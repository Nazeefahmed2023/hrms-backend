from rest_framework import serializers
from .models import Employee, Department, Role

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'code']

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id', 'name', 'level']

class EmployeeSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    role = RoleSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(write_only=True, source='department', queryset=Department.objects.all(), required=False)
    role_id = serializers.PrimaryKeyRelatedField(write_only=True, source='role', queryset=Role.objects.all(), required=False)

    class Meta:
        model = Employee
        fields = ['id', 'employee_id', 'first_name', 'last_name', 'email', 'phone', 'department', 'role', 'department_id', 'role_id', 'date_joined', 'is_active', 'profile_photo']
