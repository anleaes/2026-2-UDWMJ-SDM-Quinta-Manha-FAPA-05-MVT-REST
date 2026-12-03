from django.core.exceptions        import ValidationError as DjangoValidationError
from rest_framework                import viewsets
from rest_framework.exceptions     import ValidationError
from reservations.models           import Reservation
from reservations.views            import confirm_reservation
from .serializers                  import ReservationSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class ReservationViewSet(viewsets.ModelViewSet):
    queryset         = Reservation.objects.all()
    serializer_class = ReservationSerializer
    authentication_classes = [ TokenAuthentication ]
    permission_classes     = [ IsAuthenticated ]

    def confirm(self, serializer, reservation):
        for field, value in serializer.validated_data.items():
            setattr(reservation, field, value)
        try:
            confirm_reservation(reservation)
        except DjangoValidationError as error:
            if hasattr(error, "error_dict"):
                raise ValidationError(error.message_dict)
            raise ValidationError({ "detail": error.messages })
        serializer.instance = reservation

    def perform_create(self, serializer):
        self.confirm(serializer, Reservation())

    def perform_update(self, serializer):
        self.confirm(serializer, serializer.instance)