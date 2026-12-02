from django.urls    import path, include
from .              import views
from rest_framework import routers

app_name = 'api_cnhs'

router = routers.DefaultRouter()
router.register("", views.CNHViewSet, basename='cnhs')

urlpatterns = [
    path('', include(router.urls))
]