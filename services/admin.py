from django.contrib import admin

from .models import Service, ServiceCategory, ServiceImage


class ServiceImageInline(admin.TabularInline):
    model = ServiceImage
    extra = 1


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)
    search_fields = ("name",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "duration", "is_active", "order")
    list_filter = ("category", "is_active")
    list_editable = ("price", "duration", "is_active", "order")
    search_fields = ("name", "description", "full_description")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ServiceImageInline]

    fieldsets = (
        (
            "Основная информация",
            {"fields": ("category", "name", "slug", "description", "full_description")},
        ),
        ("Цена и время", {"fields": ("price", "duration", "results_time")}),
        (
            "Дополнительная информация",
            {"fields": ("preparation", "image", "is_active", "order")},
        ),
    )
