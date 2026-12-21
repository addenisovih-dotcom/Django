from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    path("", views.index, name="index"),
    path("available/", views.available, name="available"),
    path("catalog/", views.catalog, name="catalog"),
    path("<int:product_id>/", views.detail, name="detail"),
]