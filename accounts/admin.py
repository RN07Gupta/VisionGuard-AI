from django.contrib import admin

from .models import PatientProfile


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "age",
        "gender",
        "contact_number",
        "user",
        "created_at",
    )

    search_fields = (
        "full_name",
        "contact_number",
        "user__username",
        "user__email",
    )

    list_filter = (
        "gender",
        "created_at",
    )
