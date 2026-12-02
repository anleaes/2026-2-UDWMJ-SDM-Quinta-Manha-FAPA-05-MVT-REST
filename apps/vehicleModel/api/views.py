from rest_framework import viewsets
from vehicleModel.models import VehicleModel
from .serializers import VehicleModelSerializer

class VehicleModelViewSet(viewsets.ModelViewSet):
    queryset = VehicleModel.objects.all()
    serializer_class = VehicleModelSerializer