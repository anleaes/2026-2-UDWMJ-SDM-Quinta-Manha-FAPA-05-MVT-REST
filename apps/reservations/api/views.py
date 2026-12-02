from rest_framework      import viewsets
from reservations.models import Reservation
from .serializers        import ReservationSerializer

class ReservationViewSet(viewsets.ModelViewSet):
    queryset         = Reservation.objects.all()
    serializer_class = ReservationSerializer

    