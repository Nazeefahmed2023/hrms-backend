from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_payslip_pdf(payroll, filepath):
    doc = SimpleDocTemplate(filepath)
    styles = getSampleStyleSheet()

    story = [
        Paragraph(f"Payslip for {payroll.employee.first_name} {payroll.employee.last_name}", styles['Title']),
        Paragraph(f"Employee ID: {payroll.employee.employee_id}", styles['Normal']),
        Paragraph(f"Month: {payroll.month}/{payroll.year}", styles['Normal']),
        Paragraph(f"Basic: ₹{payroll.basic}", styles['Normal']),
        Paragraph(f"HRA: ₹{payroll.hra}", styles['Normal']),
        Paragraph(f"Allowances: ₹{payroll.allowances}", styles['Normal']),
        Paragraph(f"Deductions: ₹{payroll.deductions}", styles['Normal']),
        Paragraph(f"Net Pay: ₹{payroll.net_pay}", styles['Normal']),
    ]

    doc.build(story)
