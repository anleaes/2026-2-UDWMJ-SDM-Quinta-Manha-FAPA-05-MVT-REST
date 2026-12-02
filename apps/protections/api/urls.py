from django.urls    import path, include
from .              import views
from rest_framework import routers

app_name = "api_protections"

router = routers.SimpleRouter()
router.register("", views.ProtectionViewSet, basename = "protecoes")

urlpatterns = [
    path("", include(router.urls)),
]