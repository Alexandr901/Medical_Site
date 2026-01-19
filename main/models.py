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

    def get_photo_url(self):
        """Возвращает URL фото врача или URL заглушки"""
        if self.photo and hasattr(self.photo, 'url'):
            return self.photo.url
        else:
            return None

    def get_photo_display(self):
        """Возвращает HTML для отображения фото"""
        if self.photo and hasattr(self.photo, 'url'):
            return f'<img src="{self.photo.url}" class="card-img-top" alt="{self.name}" style="height: 250px; object-fit: cover;">'
        else:
            svg_doctor = '''
            <div class="card-img-top bg-light d-flex align-items-center justify-content-center" style="height: 250px;">
                <svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" fill="#6c757d" viewBox="0 0 16 16">
                    <path d="M8 8a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm2-3a2 2 0 1 1-4 0 2 2 0 0 1 4 0zm4 8c0 1-1 1-1 1H3s-1 0-1-1 1-4 6-4 6 3 6 4zm-1-.004c-.001-.246-.154-.986-.832-1.664C11.516 10.68 10.289 10 8 10c-2.29 0-3.516.68-4.168 1.332-.678.678-.83 1.418-.832 1.664h10z"/>
                </svg>
            </div>
            '''
            return svg_doctor

    class Meta:
        verbose_name = _("Врач")
        verbose_name_plural = _("Врачи")
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - {self.get_specialization_display()}"
