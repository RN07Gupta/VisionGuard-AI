from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.models import PatientProfile


def home(request):
    return render(
        request,
        "visionguard/home.html"
    )


@login_required
def dashboard(request):

    patient, created = PatientProfile.objects.get_or_create(
        user=request.user,
        defaults={
            "full_name": request.user.get_full_name()
            or request.user.username,
            "age": 1,
            "gender": "Other",
            "contact_number": "",
        }
    )

    return render(
        request,
        "visionguard/dashboard.html",
        {
            "patient": patient,
        }
    )
