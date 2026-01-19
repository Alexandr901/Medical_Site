from django.urls import path

from . import views

urlpatterns = [
    path("", views.AppointmentListView.as_view(), name="appointment_list"),
    path("create/", views.CreateAppointmentView.as_view(), name="appointment_create"),
    path("<int:pk>/", views.appointment_detail, name="appointment_detail"),
    path("<int:pk>/cancel/", views.cancel_appointment, name="appointment_cancel"),
]
