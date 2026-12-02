from rest_framework import viewsets
from vehicleModel.models import VehicleModel
from .serializers import VehicleModelSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

class VehicleModelViewSet(viewsets.ModelViewSet):
    queryset = VehicleModel.objects.all()
    serializer_class = VehicleModelSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]