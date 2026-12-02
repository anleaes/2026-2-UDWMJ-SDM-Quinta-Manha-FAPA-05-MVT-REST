from django.urls    import path, include
from .              import views
from rest_framework import routers

app_name = "api_rentals"

router = routers.SimpleRouter()
router.register("", views.RentalViewSet, basename = "locacoes")

urlpatterns = [
    path("", include(router.urls)),
]