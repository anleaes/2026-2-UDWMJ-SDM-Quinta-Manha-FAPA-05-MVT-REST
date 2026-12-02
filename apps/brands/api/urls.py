from django.urls            import path, include
from .                      import views
from rest_framework         import routers

app_name = 'api_brands'

router = routers.DefaultRouter()
router.register("", views.BrandViewSet, basename='marcas')

urlpatterns = [
    path("", include(router.urls))
]