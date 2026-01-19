from django.urls import path

from . import views

urlpatterns = [
    path("", views.ServiceListView.as_view(), name="service_list"),
    path(
        "category/<int:pk>/", views.CategoryDetailView.as_view(), name="category_detail"
    ),
    path("<slug:slug>/", views.ServiceDetailView.as_view(), name="service_detail"),
]
