from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class CustomUser(AbstractUser):
    GENDER_CHOICES = [
        ("M", "Мужской"),
        ("F", "Женский"),
        ("O", "Другое"),
    ]

    phone_number = models.CharField(_("Номер телефона"), max_length=20)
    date_of_birth = models.DateField(_("Дата рождения"), null=True, blank=True)
    gender = models.CharField(
        _("Пол"), max_length=1, choices=GENDER_CHOICES, blank=True
    )
    address = models.TextField(_("Адрес"), blank=True)
    passport_number = models.CharField(_("Номер паспорта"), max_length=20, blank=True)
    insurance_number = models.CharField(_("Номер страховки"), max_length=50, blank=True)
    profile_picture = models.ImageField(
        _("Фото профиля"), upload_to="profiles/", blank=True
    )

    class Meta:
        verbose_name = _("Пользователь")
        verbose_name_plural = _("Пользователи")

    def __str__(self):
        return f"{self.get_full_name()} ({self.email})"


class PatientProfile(models.Model):
    user = models.OneToOneField(
        CustomUser, on_delete=models.CASCADE, related_name="patient_profile"
    )
    blood_type = models.CharField(_("Группа крови"), max_length=10, blank=True)
    allergies = models.TextField(_("Аллергии"), blank=True)
    chronic_diseases = models.TextField(_("Хронические заболевания"), blank=True)
    emergency_contact_name = models.CharField(
        _("Имя экстренного контакта"), max_length=100, blank=True
    )
    emergency_contact_phone = models.CharField(
        _("Телефон экстренного контакта"), max_length=20, blank=True
    )
    notes = models.TextField(_("Заметки"), blank=True)

    class Meta:
        verbose_name = _("Профиль пациента")
        verbose_name_plural = _("Профили пациентов")

    def __str__(self):
        return f"Профиль пациента: {self.user.get_full_name()}"
