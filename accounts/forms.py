from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import PatientProfile


class RegisterForm(UserCreationForm):
    
    username = forms.CharField(
    max_length=150,
    required=True,
    widget=forms.TextInput(
        attrs={
            "class": "form-control",
            "placeholder": "Choose a username"
            }
        )
    )

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your email"
            }
        )
    )

    full_name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your full name"
            }
        )
    )

    age = forms.IntegerField(
        required=True,
        min_value=1,
        max_value=120,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter your age"
            }
        )
    )

    gender = forms.ChoiceField(
        required=True,
        choices=PatientProfile.GENDER_CHOICES,
        widget=forms.Select(
            attrs={
                "class": "form-control"
            }
        )
    )

    contact_number = forms.CharField(
        max_length=15,
        required=True,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter contact number"
            }
        )
    )

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "An account with this email already exists."
            )

        return email

    def clean_contact_number(self):
        contact_number = self.cleaned_data["contact_number"]

        if not contact_number.isdigit():
            raise forms.ValidationError(
                "Contact number must contain only digits."
            )

        if len(contact_number) != 10:
            raise forms.ValidationError(
                "Contact number must contain exactly 10 digits."
            )

        return contact_number

    def save(self, commit=True):

        user = super().save(commit=commit)

        if commit:

            PatientProfile.objects.create(
                user=user,
                full_name=self.cleaned_data["full_name"],
                age=self.cleaned_data["age"],
                gender=self.cleaned_data["gender"],
                contact_number=self.cleaned_data["contact_number"],
            )

        return user