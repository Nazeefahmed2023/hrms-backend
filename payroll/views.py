from rest_framework import viewsets
from .models import Payroll
from .serializers import PayrollSerializer
from payroll.tasks import generate_monthly_payroll
from rest_framework.decorators import action
from rest_framework.response import Response

from django.http import FileResponse
from .utils import generate_payslip_pdf


class PayrollViewSet(viewsets.ModelViewSet):
    queryset = Payroll.objects.all()
    serializer_class = PayrollSerializer

    @action(detail=False, methods=['post'])
    def generate(self, request):
        month = int(request.data.get('month'))
        year = int(request.data.get('year'))
        # Dispatch celery task
        generate_monthly_payroll.delay(month, year)
        return Response({'status': 'scheduled'})


class PayrollViewSet(viewsets.ModelViewSet):

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        payroll = self.get_object()
        filepath = f"/tmp/payslip_{payroll.id}.pdf"
        generate_payslip_pdf(payroll, filepath)
        return FileResponse(open(filepath, 'rb'), filename="payslip.pdf")