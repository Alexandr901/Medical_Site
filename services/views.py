from django.shortcuts import get_object_or_404, render
from django.views.generic import DetailView, ListView

from .models import Service, ServiceCategory


class ServiceListView(ListView):
    model = Service
    template_name = "services/service_list.html"
    context_object_name = "services"

    def get_queryset(self):
        return Service.objects.filter(is_active=True).select_related("category")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = ServiceCategory.objects.all()
        return context


class ServiceDetailView(DetailView):
    model = Service
    template_name = "services/service_detail.html"
    context_object_name = "service"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["related_services"] = Service.objects.filter(
            category=self.object.category, is_active=True
        ).exclude(id=self.object.id)[:4]
        return context


class CategoryDetailView(DetailView):
    model = ServiceCategory
    template_name = "services/category_detail.html"
    context_object_name = "category"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["services"] = self.object.services.filter(is_active=True)
        return context
