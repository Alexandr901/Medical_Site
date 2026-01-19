from django.db import models
from django.utils.translation import gettext_lazy as _


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ("new", "Новое"),
        ("read", "Прочитано"),
        ("answered", "Отвечено"),
        ("archived", "В архиве"),
    ]

    name = models.CharField(_("Имя"), max_length=100)
    email = models.EmailField(_("Email"))
    phone = models.CharField(_("Телефон"), max_length=20, blank=True)
    subject = models.CharField(_("Тема"), max_length=200)
    message = models.TextField(_("Сообщение"))
    status = models.CharField(
        _("Статус"), max_length=20, choices=STATUS_CHOICES, default="new"
    )
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)

    class Meta:
        verbose_name = _("Сообщение")
        verbose_name_plural = _("Сообщения")
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Branch(models.Model):
    name = models.CharField(_("Название филиала"), max_length=200)
    address = models.TextField(_("Адрес"))
    phone = models.CharField(_("Телефон"), max_length=20)
    email = models.EmailField(_("Email"))
    latitude = models.DecimalField(_("Широта"), max_digits=9, decimal_places=6)
    longitude = models.DecimalField(_("Долгота"), max_digits=9, decimal_places=6)
    working_hours = models.TextField(_("Режим работы"))
    is_main = models.BooleanField(_("Главный филиал"), default=False)

    class Meta:
        verbose_name = _("Филиал")
        verbose_name_plural = _("Филиалы")

    def __str__(self):
        return self.name
