from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Attendance, Leave
from .serializers import AttendanceSerializer, LeaveSerializer
from employees.models import Employee
import datetime

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    @action(detail=False, methods=['post'])
    def check_in(self, request):
        emp_id = request.data.get('employee_id')
        try:
            emp = Employee.objects.get(id=emp_id)
        except Employee.DoesNotExist:
            return Response({'detail': 'Employee not found'}, status=404)
        today = datetime.date.today()
        obj, created = Attendance.objects.get_or_create(employee=emp, date=today)
        if not obj.check_in:
            obj.check_in = datetime.datetime.now()
            obj.save()
        return Response(AttendanceSerializer(obj).data)

    @action(detail=False, methods=['post'])
    def check_out(self, request):
        emp_id = request.data.get('employee_id')
        try:
            emp = Employee.objects.get(id=emp_id)
        except Employee.DoesNotExist:
            return Response({'detail': 'Employee not found'}, status=404)
        today = datetime.date.today()
        try:
            obj = Attendance.objects.get(employee=emp, date=today)
            obj.check_out = datetime.datetime.now()
            # calculate worked_hours if check_in exists
            if obj.check_in:
                delta = obj.check_out - obj.check_in
                obj.worked_hours = round(delta.total_seconds() / 3600, 2)
            obj.save()
            return Response(AttendanceSerializer(obj).data)
        except Attendance.DoesNotExist:
            return Response({'detail': 'No check-in found'}, status=400)

class LeaveViewSet(viewsets.ModelViewSet):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        leave = self.get_object()
        leave.status = 'APPROVED'
        leave.save()
        return Response({'status': 'approved'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        leave = self.get_object()
        leave.status = 'REJECTED'
        leave.save()
        return Response({'status': 'rejected'})
