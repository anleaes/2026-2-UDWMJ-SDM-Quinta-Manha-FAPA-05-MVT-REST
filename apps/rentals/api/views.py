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

        def perform_update(self, serializer):
            rental = serializer.instance
            data   = serializer.validated_data

            if rental.status != Rental.Status.OPEN:
                raise ValidationError({ "detail": [ "A locação já foi encerrada." ] })
            if "reservation" in data and data["reservation"].pk != rental.reservation_id:
                raise ValidationError({ "reservation": [ "A reserva da locação não pode ser alterada." ] })
            if "gas_fee" in data or "damage_fee" in data:
                gas    = data.get("gas_fee", rental.gas_fee)
                damage = data.get("damage_fee", rental.damage_fee)
                note   = data.get("fees_justification", rental.fees_justification)
                if (gas or damage) and not note.strip():
                    raise ValidationError({ "fees_justification": [ "Justifique as taxas cobradas." ] })

            serializer.save()

    @transaction.atomic
    def perform_destroy(self, instance):
        if instance.status != Rental.Status.OPEN:
            raise ValidationError({ "detail": [ "A locação já foi encerrada." ] })
        booking = instance.reservation
        instance.delete()
        booking.status = Reservation.Status.CONFIRMED
        booking.save(update_fields = [ "status" ])