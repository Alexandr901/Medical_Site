from django import forms
from django.utils import timezone

from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["service", "doctor", "date_time", "symptoms"]
        widgets = {
            "date_time": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "symptoms": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date_time"].widget.attrs["min"] = timezone.now().strftime(
            "%Y-%m-%dT%H:%M"
        )

    def clean_date_time(self):
        date_time = self.cleaned_data.get("date_time")
        if date_time and date_time < timezone.now():
            raise forms.ValidationError("Нельзя записаться на прошедшее время")
        return date_time
