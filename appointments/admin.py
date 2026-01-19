from django.contrib import admin

from .models import Appointment, DiagnosticResult


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient", "service", "doctor", "date_time", "status", "created_at")
    list_filter = ("status", "date_time", "doctor")
    search_fields = (
        "patient__email",
        "patient__first_name",
        "patient__last_name",
        "service__name",
    )
    list_editable = ("status",)
    date_hierarchy = "date_time"

    fieldsets = (
        (
            "Основная информация",
            {"fields": ("patient", "service", "doctor", "date_time", "status")},
        ),
        ("Дополнительная информация", {"fields": ("symptoms", "notes")}),
    )


@admin.register(DiagnosticResult)
class DiagnosticResultAdmin(admin.ModelAdmin):
    list_display = ("appointment", "created_at", "next_appointment_date")
    search_fields = (
        "appointment__patient__email",
        "appointment__patient__first_name",
        "appointment__patient__last_name",
    )
    list_filter = ("created_at", "next_appointment_date")

    fieldsets = (
        ("Основная информация", {"fields": ("appointment", "file", "description")}),
        (
            "Рекомендации",
            {"fields": ("doctor_notes", "recommendations", "next_appointment_date")},
        ),
    )
