from django.db import models
from django.contrib.auth.models import User

class Patient(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name="patients")
    name = models.CharField(max_length=255)
    dob = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}"

class Case(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="cases")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.patient.name}"

class DiagnosisSession(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="sessions")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Session {self.id} for {self.case.title}"

class Message(models.Model):
    session = models.ForeignKey(DiagnosisSession, on_delete=models.CASCADE, related_name="messages")
    sender = models.CharField(max_length=10)  # 'doctor' or 'ai'
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.text[:40]}"

class TreatmentPlan(models.Model):
    case = models.OneToOneField(Case, on_delete=models.CASCADE, related_name="treatment_plan")
    plan_text = models.TextField()
    auto_saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Treatment for {self.case.title}"
