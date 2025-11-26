import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings

from .forms import RegisterForm, LoginForm, PatientForm, CaseForm
from .models import Patient, Case, DiagnosisSession, Message, TreatmentPlan

import openai

# configure openai
openai.api_key = settings.OPENAI_API_KEY


def home(request):
    # If user is logged in, redirect to dashboard
    if request.user.is_authenticated:
        return redirect("dashboard")  # replace "dashboard" with your dashboard URL name
    # Otherwise, show the home page
    return render(request, "app/home.html")

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "app/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(request,
                                username=form.cleaned_data["username"],
                                password=form.cleaned_data["password"])
            if user:
                login(request, user)
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid credentials")
    else:
        form = LoginForm()
    return render(request, "app/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("home")

@login_required
def dashboard(request):
    # quick stats
    patients_count = Patient.objects.filter(doctor=request.user).count()
    cases_count = Case.objects.filter(patient__doctor=request.user).count()
    return render(request, "app/dashboard.html", {"patients_count": patients_count, "cases_count": cases_count})

@login_required
def patients_list(request):
    patients = Patient.objects.filter(doctor=request.user).order_by("-created_at")
    return render(request, "app/patients.html", {"patients": patients})

@login_required
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            print("True")
            p = form.save(commit=False)
            p.doctor = request.user
            p.save()
            return redirect("patients")
        else:
            print("Form errors:", form.errors)
    else:
        print("False")
        form = PatientForm()
    return render(request, "app/patients.html", {"form": form, "creating": True})

@login_required
def cases_list(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id, doctor=request.user)
    cases = patient.cases.all().order_by("-created_at")
    return render(request, "app/cases.html", {"patient": patient, "cases": cases})

@login_required
def case_create(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id, doctor=request.user)
    if request.method == "POST":
        form = CaseForm(request.POST)
        if form.is_valid():
            c = form.save(commit=False)
            c.patient = patient
            c.save()
            return redirect("cases", patient_id=patient.id)
    else:
        form = CaseForm()
    return render(request, "app/cases.html", {"patient": patient, "form": form, "creating": True})

@login_required
def chat_view(request, case_id):
    print('---------------->',openai.api_key)
    case = get_object_or_404(Case, pk=case_id, patient__doctor=request.user)
    session = case.sessions.order_by("-created_at").first()
    if not session:
        session = DiagnosisSession.objects.create(case=case)

    if request.method == "POST":
        doctor_text = request.POST.get("message", "").strip()
        if doctor_text:
            # save doctor message
            Message.objects.create(session=session, sender="doctor", text=doctor_text)

            # Build prompt with case & patient context
            patient = case.patient
            prompt = (
                "You are a helpful medical assistant for doctors. "
                f"Patient: {patient.name}. Case: {case.title}. Case details: {case.description}. "
                f"Doctor: {doctor_text}\n\n"
                "Provide a short diagnosis and a treatment plan. Use headings: Diagnosis, Treatment Plan, Follow-up."
            )

            # Call OpenAI
            ai_text = ""
            try:
                resp = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=600,
                )
                ai_text = resp["choices"][0]["message"]["content"]
            except Exception as e:
                ai_text = f"[OpenAI error: {str(e)}]"

            # save AI message
            Message.objects.create(session=session, sender="ai", text=ai_text)

            # Auto-save treatment plan (save full ai_text)
            TreatmentPlan.objects.update_or_create(case=case, defaults={"plan_text": ai_text})

            return redirect("chat", case_id=case.id)

    messages_list = session.messages.all().order_by("created_at")
    # fetch treatment plan if any
    try:
        plan = case.treatment_plan.plan_text
    except TreatmentPlan.DoesNotExist:
        plan = None

    return render(request, "app/chat.html", {
        "case": case,
        "session": session,
        "messages": messages_list,
        "treatment": plan,
    })

@login_required
def treatment_view(request, case_id):
    case = get_object_or_404(Case, pk=case_id, patient__doctor=request.user)
    try:
        plan = case.treatment_plan.plan_text
    except TreatmentPlan.DoesNotExist:
        plan = None
    return render(request, "app/treatment.html", {"case": case, "treatment": plan})
