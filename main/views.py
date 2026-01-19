from django.shortcuts import render
from django.views.generic import TemplateView

from contacts.forms import ContactForm
from services.models import Service

from .models import Doctor, HomePageContent, SiteSetting


class HomePageView(TemplateView):
    template_name = "main/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["home_content"] = HomePageContent.objects.first()
        context["services"] = Service.objects.filter(is_active=True)[:6]
        context["doctors"] = Doctor.objects.filter(is_active=True)[:4]
        context["contact_form"] = ContactForm()
        return context


class AboutPageView(TemplateView):
    template_name = "main/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["doctors"] = Doctor.objects.filter(is_active=True)
        return context
