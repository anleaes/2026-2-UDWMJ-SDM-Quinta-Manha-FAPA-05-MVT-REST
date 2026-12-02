from rest_framework import viewsets
from rentals.models import Rental
from .serializers   import RentalSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class RentalViewSet(viewsets.ModelViewSet):
    queryset         = Rental.objects.all()
    serializer_class = RentalSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]
    