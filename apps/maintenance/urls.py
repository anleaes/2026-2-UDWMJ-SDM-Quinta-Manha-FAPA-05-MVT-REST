from django.urls import path
from .           import views

app_name = "api_maintenance"

urlpatterns = [
    path("adicionar/", views.add_maintenance, name = "add_maintenance"),
    path("listar/", views.list_maintenance, name = "list_maintenance"),
    path("editar/<int:id>/", views.edit_maintenance, name = "edit_maintenance"),
    path("excluir/<int:id>/", views.delete_maintenance, name = "delete_maintenance"),
]
