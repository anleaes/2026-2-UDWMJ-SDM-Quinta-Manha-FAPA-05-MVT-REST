from django.urls import path
from .           import views

app_name = "rentals"

urlpatterns = [
    path("adicionar/", views.add_rental, name = "add_rental"),
    path("listar/", views.list_rentals, name = "list_rentals"),
    path("editar/<int:id>/", views.edit_rental, name = "edit_rental"),
    path("excluir/<int:id>/", views.delete_inspection, name = "delete_inspection"),
]
