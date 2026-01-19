from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, ListView

from .forms import AppointmentForm
from .models import Appointment, DiagnosticResult


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = "appointments/appointment_list.html"
    context_object_name = "appointments"

    def get_queryset(self):
        return Appointment.objects.filter(patient=self.request.user).order_by(
            "-date_time"
        )


class CreateAppointmentView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "appointments/appointment_create.html"
    success_url = reverse_lazy("appointment_list")

    def form_valid(self, form):
        form.instance.patient = self.request.user
        messages.success(self.request, "Запись успешно создана!")
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["initial"] = {"patient": self.request.user}
        return kwargs


@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient=request.user)

    try:
        diagnostic_result = appointment.diagnostic_result
    except DiagnosticResult.DoesNotExist:
        diagnostic_result = None

    return render(
        request,
        "appointments/appointment_detail.html",
        {
            "appointment": appointment,
            "diagnostic_result": diagnostic_result,
        },
    )


@login_required
def cancel_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient=request.user)

    if appointment.date_time > timezone.now() and appointment.status in [
        "pending",
        "confirmed",
    ]:
        appointment.status = "cancelled"
        appointment.save()
        messages.success(request, "Запись успешно отменена!")
    else:
        messages.error(request, "Невозможно отменить эту запись.")

    return redirect("appointment_list")
