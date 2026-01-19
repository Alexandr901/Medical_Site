from django.contrib import admin

from .models import Branch, ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("name", "email", "subject", "message")
    list_editable = ("status",)
    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        (
            "Информация о сообщении",
            {"fields": ("name", "email", "phone", "subject", "message")},
        ),
        ("Статус", {"fields": ("status", "created_at", "updated_at")}),
    )


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "phone", "email", "is_main")
    list_filter = ("is_main",)
    search_fields = ("name", "address", "phone", "email")

    fieldsets = (
        (
            "Основная информация",
            {"fields": ("name", "address", "phone", "email", "is_main")},
        ),
        ("Геолокация", {"fields": ("latitude", "longitude")}),
        ("Режим работы", {"fields": ("working_hours",)}),
    )
