from django.urls import path, include
from . import views
from rest_framework import routers

app_name = "api_vehicleModel"

router = routers.DefaultRouter()
router.register("", views.VehicleModelViewSet, basename="modelos")

urlpatterns = [
    path("", include(router.urls))
]