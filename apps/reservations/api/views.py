from rest_framework      import viewsets
from reservations.models import Reservation
from .serializers        import ReservationSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class ReservationViewSet(viewsets.ModelViewSet):
    queryset         = Reservation.objects.all()
    serializer_class = ReservationSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]
