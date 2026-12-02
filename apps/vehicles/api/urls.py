from django.urls    import path, include
from .              import views
from rest_framework import routers

app_name = 'api_vehicles'

router = routers.DefaultRouter()
router.register("", views.VehicleViewSet, basename='veiculos')

urlpatterns = [
    path('', include(router.urls))
]