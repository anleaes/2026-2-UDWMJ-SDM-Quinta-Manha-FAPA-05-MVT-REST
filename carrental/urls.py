"""
URL configuration for carrental project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib                 import admin
from django.urls                    import path, include
from django.conf.urls.static        import static
from django.conf                    import settings
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls", namespace = "core")),

    path("funcionarios/", include("employees.urls", namespace = "employees")),
    path("api/funcionarios/", include("employees.api.urls", namespace = "api_employees")),

    path("locacoes/", include("rentals.urls", namespace = "rentals")),
    path("api/locacoes/", include("rentals.api.urls", namespace = "api_rentals")),

    path("manutencoes/", include("maintenance.urls", namespace = "maintenance")),
    path("api/manutencoes/", include("maintenance.api.urls", namespace = "api_maintenance")),

    path("vistorias/", include("inspections.urls", namespace="inspections")),
    path("api/vistorias/", include("inspections.api.urls", namespace="api_inspections")),

    path("contas/", include("accounts.urls", namespace = "accounts")),
    path("api/token-autenticacao/", obtain_auth_token),

    path("marcas/", include("brands.urls", namespace = "brands")),
    path("api/marcas/", include("brands.api.urls", namespace = "api_brands")),

    path("categorias/", include("categories.urls", namespace="categories")),
    path("api/categorias/", include("categories.api.urls", namespace="api_categories")),

    path("clientes/", include("clients.urls", namespace="clients")),
    path("api/clientes/", include("clients.api.urls", namespace = "api_clients")),

    path("protecoes/", include("protections.urls", namespace="protections")),
    path("api/protecoes/", include("protections.api.urls", namespace = "api_protections")),

    path("modelos/", include("vehicleModel.urls", namespace="vehicleModel")),
    path("api/modelos/", include("vehicleModel.api.urls", namespace="api_vehicleModel")),

    path("veiculos/", include("vehicles.urls", namespace="vehicles")),
    path("api/veiculos/", include("vehicles.api.urls", namespace="api_vehicles")),

    path("cnhs/", include("cnhs.urls", namespace="cnhs")),
    path("api/cnhs/", include("cnhs.api.urls", namespace="api_cnhs")),

    path("reservas/", include("reservations.urls", namespace="reservations")),
    path("api/reservas/", include("reservations.api.urls", namespace = "api_reservations")),

    path("pagamentos/", include("payments.urls", namespace = "payments")),
    path("api/pagamentos/", include("payments.api.urls", namespace = "api_payments")),
]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
