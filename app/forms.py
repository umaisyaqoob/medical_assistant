from django import forms
from .models import Patient, Case
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
        'placeholder': 'Enter password'
    }))
    
    class Meta:
        model = User
        fields = ("username", "email", "password")
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter username'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter email'
            }),
        }

class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
        'placeholder': 'Username'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
        'placeholder': 'Password'
    }))

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ("name", "dob", "notes")
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Patient Name'
            }),
            'dob': forms.DateInput(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'type': 'date'  # ensures date picker appears in browsers
            }),
            'notes': forms.Textarea(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'rows': 4,
                'placeholder': 'Additional notes'
            }),
        }

class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = ("title", "description")
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Case Title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'border rounded px-3 py-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-500',
                'rows': 4,
                'placeholder': 'Case Description'
            }),
        }
