from rest_framework                import viewsets
from maintenance.models            import Maintenance
from .serializers                  import MaintenanceSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class MaintenanceViewSet(viewsets.ModelViewSet):
    queryset               = Maintenance.objects.all()
    serializer_class       = MaintenanceSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]
