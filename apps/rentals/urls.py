from django.urls import path
from .           import views

app_name = "inspections"

urlpatterns = [
    path("adicionar/", views.add_rental, name = "add_rental"),
    path("listar/", views.list_inspections, name = "list_inspections"),
    path("editar/<int:id>/", views.edit_inspection, name = "edit_inspection"),
    path("excluir/<int:id>/", views.delete_inspection, name = "delete_inspection"),
]
