from rest_framework                import viewsets
from inspections.models            import Inspection
from .serializers                  import InspectionSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class InspectionViewSet(viewsets.ModelViewSet):
    queryset               = Inspection.objects.all()
    serializer_class       = InspectionSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes     = [IsAuthenticated]
