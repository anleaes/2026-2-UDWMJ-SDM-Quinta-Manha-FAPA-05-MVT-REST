from rest_framework     import viewsets
from protections.models import Protection
from .serializers       import ProtectionSerializer

class ProtectionViewSet(viewsets.ModelViewSet):
    queryset         = Protection.objects.all()
    serializer_class = ProtectionSerializer