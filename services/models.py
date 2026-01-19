from django.db import models
from django.utils.translation import gettext_lazy as _


class ServiceCategory(models.Model):
    name = models.CharField(_("Название категории"), max_length=100)
    description = models.TextField(_("Описание категории"), blank=True)
    icon = models.CharField(
        _("Иконка"), max_length=50, help_text="Имя класса иконки FontAwesome"
    )
    order = models.IntegerField(_("Порядок"), default=0)

    class Meta:
        verbose_name = _("Категория услуг")
        verbose_name_plural = _("Категории услуг")
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class Service(models.Model):
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name="services",
        verbose_name=_("Категория"),
    )
    name = models.CharField(_("Название услуги"), max_length=200)
    slug = models.SlugField(_("URL-адрес"), unique=True)
    description = models.TextField(_("Краткое описание"))
    full_description = models.TextField(_("Полное описание"))
    price = models.DecimalField(_("Цена"), max_digits=10, decimal_places=2)
    duration = models.IntegerField(
        _("Длительность (минут)"), help_text="Примерная длительность процедуры"
    )
    preparation = models.TextField(_("Подготовка к процедуре"), blank=True)
    results_time = models.CharField(_("Срок получения результатов"), max_length=100)
    image = models.ImageField(_("Изображение"), upload_to="services/")
    is_active = models.BooleanField(_("Активна"), default=True)
    order = models.IntegerField(_("Порядок"), default=0)
    created_at = models.DateTimeField(_("Дата создания"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Дата обновления"), auto_now=True)

    class Meta:
        verbose_name = _("Услуга")
        verbose_name_plural = _("Услуги")
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class ServiceImage(models.Model):
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name=_("Услуга"),
    )
    image = models.ImageField(_("Изображение"), upload_to="services/gallery/")
    description = models.CharField(_("Описание"), max_length=200, blank=True)
    order = models.IntegerField(_("Порядок"), default=0)

    class Meta:
        verbose_name = _("Изображение услуги")
        verbose_name_plural = _("Изображения услуг")
        ordering = ["order"]

    def __str__(self):
        return f"Изображение для {self.service.name}"
