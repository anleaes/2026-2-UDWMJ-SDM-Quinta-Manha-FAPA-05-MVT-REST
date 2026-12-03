from django.db                     import transaction
from django.utils                  import timezone
from rest_framework                import viewsets
from rest_framework.exceptions     import ValidationError
from rentals.models                import Rental
from reservations.models           import Reservation
from vehicles.models               import Vehicle
from .serializers                  import RentalSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class RentalViewSet(viewsets.ModelViewSet):
    queryset         = Rental.objects.all()
    serializer_class = RentalSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]