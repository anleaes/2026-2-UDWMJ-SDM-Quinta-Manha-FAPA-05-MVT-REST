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

    @transaction.atomic
    def perform_create(self, serializer):
        booking  = Reservation.objects.select_for_update().get(pk = serializer.validated_data["reservation"].pk)
        employee = serializer.validated_data["opened_by"]
        car      = Vehicle.objects.select_for_update().get(pk = booking.vehicle_id)
        busy     = Rental.objects.filter(reservation__vehicle = car, status = Rental.Status.OPEN)

        if booking.status != Reservation.Status.CONFIRMED or Rental.objects.filter(reservation = booking).exists():
            raise ValidationError({ "reservation": [ "Esta reserva já não está disponível." ] })
        if not car.is_active or not booking.client.is_active or busy.exists():
            raise ValidationError({ "reservation": [ "Confira o cliente e a disponibilidade do veículo." ] })
        if not employee.isactive:
            raise ValidationError({ "opened_by": [ "O funcionário que abre a locação deve estar ativo." ] })

        serializer.save(pickup_date = timezone.now())
        booking.status = Reservation.Status.FULFILLED
        booking.save(update_fields = [ "status" ])