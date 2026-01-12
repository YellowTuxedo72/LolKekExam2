from django.urls import path
from . import views

app_name = "biblioteka"

urlpatterns = [
    path("home/", views.home_view, name='home'),
    path("catalog/", views.catalog_view, name='catalog'),
]