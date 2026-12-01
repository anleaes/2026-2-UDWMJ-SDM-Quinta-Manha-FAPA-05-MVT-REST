from django.urls import path
from . import views

app_name = "inspections"

urlpatterns = [
     path("listar/", views.list_inspections, name="list_inspections"),
]