from django.contrib import admin

from .models import Doctor, HomePageContent, SiteSetting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ("site_name", "phone_number", "email")

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()


@admin.register(HomePageContent)
class HomePageContentAdmin(admin.ModelAdmin):
    list_display = ("title",)

    def has_add_permission(self, request):
        return not HomePageContent.objects.exists()


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "specialization",
        "qualification",
        "experience",
        "is_active",
    )
    list_filter = ("specialization", "is_active")
    search_fields = ("name", "specialization", "qualification")
