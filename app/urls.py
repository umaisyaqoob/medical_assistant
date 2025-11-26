from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("", views.home, name="home"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # patients
    path("patients/", views.patients_list, name="patients"),
    path("patients/create/", views.patient_create, name="patient_create"),

    # cases
    path("patients/<int:patient_id>/cases/", views.cases_list, name="cases"),
    path("patients/<int:patient_id>/cases/create/", views.case_create, name="case_create"),

    # session/chat
    path("cases/<int:case_id>/chat/", views.chat_view, name="chat"),
    path("cases/<int:case_id>/treatment/", views.treatment_view, name="treatment"),
]
