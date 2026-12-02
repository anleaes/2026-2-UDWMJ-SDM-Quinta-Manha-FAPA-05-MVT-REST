from rest_framework     import viewsets
from protections.models import Protection
from .serializers       import ProtectionSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class ProtectionViewSet(viewsets.ModelViewSet):
    queryset         = Protection.objects.all()
    serializer_class = ProtectionSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]