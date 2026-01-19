from django.db import models
from django.utils.translation import gettext_lazy as _


class SiteSetting(models.Model):
    site_name = models.CharField(_("Название сайта"), max_length=100)
    site_description = models.TextField(_("Описание сайта"))
    site_logo = models.ImageField(_("Логотип"), upload_to="site/logo/", blank=True)
    phone_number = models.CharField(_("Номер телефона"), max_length=20)
    email = models.EmailField(_("Email"))
    address = models.TextField(_("Адрес"))
    working_hours = models.TextField(_("Режим работы"))
    facebook_url = models.URLField(_("Facebook"), blank=True)
    instagram_url = models.URLField(_("Instagram"), blank=True)
    twitter_url = models.URLField(_("Twitter"), blank=True)

    class Meta:
        verbose_name = _("Настройка сайта")
        verbose_name_plural = _("Настройки сайта")

    def __str__(self):
        return self.site_name


class HomePageContent(models.Model):
    title = models.CharField(_("Заголовок"), max_length=200)
    subtitle = models.TextField(_("Подзаголовок"))
    main_image = models.ImageField(_("Основное изображение"), upload_to="home/")
    about_title = models.CharField(_("Заголовок о компании"), max_length=200)
    about_content = models.TextField(_("Текст о компании"))
    about_image = models.ImageField(
        _("Изображение о компании"), upload_to="home/about/"
    )
    services_title = models.CharField(_("Заголовок услуг"), max_length=200)
    services_description = models.TextField(_("Описание услуг"))

    class Meta:
        verbose_name = _("Контент главной страницы")
        verbose_name_plural = _("Контент главной страницы")

    def __str__(self):
        return self.title


class Doctor(models.Model):
    SPECIALIZATION_CHOICES = [
        ("cardiologist", "Кардиолог"),
        ("neurologist", "Невролог"),
        ("radiologist", "Радиолог"),
        ("surgeon", "Хирург"),
        ("therapist", "Терапевт"),
        ("other", "Другое"),
    ]

    name = models.CharField(_("Имя"), max_length=100)
    specialization = models.CharField(
        _("Специализация"), max_length=50, choices=SPECIALIZATION_CHOICES
    )
    qualification = models.CharField(_("Квалификация"), max_length=200)
    experience = models.IntegerField(_("Опыт работы (лет)"))
    photo = models.ImageField(_("Фото"), upload_to="doctors/")
    description = models.TextField(_("Описание"))
    is_active = models.BooleanField(_("Активен"), default=True)

    class Meta:
        verbose_name = _("Врач")
        verbose_name_plural = _("Врачи")
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - {self.get_specialization_display()}"
