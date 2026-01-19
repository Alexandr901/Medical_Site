from django.db import models
from django.utils.translation import gettext_lazy as _

from accounts.models import CustomUser
from services.models import Service


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("pending", "Ожидание"),
        ("confirmed", "Подтверждено"),
        ("completed", "Завершено"),
        ("cancelled", "Отменено"),
        ("no_show", "Не явился"),
    ]

    patient = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="appointments",
        verbose_name=_("Пациент"),
    )
    service = models.ForeignKey(
        Service, on_delete=models.CASCADE, verbose_name=_("Услуга")
    )
    doctor = models.ForeignKey(
        "main.Doctor",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Врач"),
    )
    date_time = models.DateTimeField(_("Дата и время приема"))
    status = models.CharField(
        _("Статус"), max_length=20, choices=STATUS_CHOICES, default="pending"
    )
    symptoms = models.TextField(_("Симптомы/Жалобы"), blank=True)
    notes = models.TextField(_("Заметки врача"), blank=True)
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)

    class Meta:
        verbose_name = _("Запись на прием")
        verbose_name_plural = _("Записи на прием")
        ordering = ["-date_time"]

    def __str__(self):
        return (
            f"{self.patient.get_full_name()} - {self.service.name} - {self.date_time}"
        )


class DiagnosticResult(models.Model):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name="diagnostic_result",
        verbose_name=_("Запись на прием"),
    )
    file = models.FileField(_("Файл результата"), upload_to="diagnostic_results/")
    description = models.TextField(_("Описание результатов"))
    doctor_notes = models.TextField(_("Заметки врача"), blank=True)
    recommendations = models.TextField(_("Рекомендации"), blank=True)
    next_appointment_date = models.DateField(
        _("Дата следующего приема"), null=True, blank=True
    )
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)

    class Meta:
        verbose_name = _("Результат диагностики")
        verbose_name_plural = _("Результаты диагностики")

    def __str__(self):
        return f"Результаты для {self.appointment}"
