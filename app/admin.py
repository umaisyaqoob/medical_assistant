from django.contrib import admin
from .models import Patient, Case, DiagnosisSession, Message, TreatmentPlan

admin.site.register(Patient)
admin.site.register(Case)
admin.site.register(DiagnosisSession)
admin.site.register(Message)
admin.site.register(TreatmentPlan)
