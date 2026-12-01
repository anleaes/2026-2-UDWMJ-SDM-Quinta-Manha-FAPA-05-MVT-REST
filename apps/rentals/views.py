from django.shortcuts               import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http                    import HttpRequest, HttpResponse
from .forms                         import RentalForm
from .models                        import Rental
from django.db                      import transaction
from django.utils                   import timezone
from employees.models               import Employee
from inspections.forms              import InspectionForm
from inspections.models             import Inspection
from reservations.models            import Reservation
from vehicles.models                import Vehicle

# Create your views here.
@login_required
@transaction.atomic
def add_rental(request: HttpRequest) -> HttpResponse:
    data = request.POST if request.method == "POST" else None
    form = RentalForm(data, request.FILES or None)
    inspection_form = InspectionForm(data, request.FILES or None)

    active = Employee.objects.filter(isactive=True)
    form.fields["opened_by"].queryset = active
    inspection_form.fields["employee"].queryset = active
    form.fields["reservation"].queryset = Reservation.objects.filter(
        status=Reservation.Status.CONFIRMED,
        rental__isnull=True,
        client__is_active=True,
        vehicle__is_active=True,
    )

    if request.method == "POST":
        rental_ok = form.is_valid()
        inspection_ok = inspection_form.is_valid()

        if rental_ok and inspection_ok:
            f = form.save(commit=False)
            item = inspection_form.save(commit=False)
            booking = get_object_or_404(
                Reservation.objects.select_for_update(), pk=f.reservation_id
            )
            car = get_object_or_404(Vehicle.objects.select_for_update(), pk=booking.vehicle_id)
            busy = Rental.objects.filter(reservation__vehicle=car, status=Rental.Status.OPEN)

            if booking.status != Reservation.Status.CONFIRMED or Rental.objects.filter(reservation=booking).exists():
                form.add_error("reservation", "Esta reserva já não está disponível.")
            elif not car.is_active or not booking.client.is_active or busy.exists():
                form.add_error("reservation", "Confira o cliente e a disponibilidade do veículo.")
            elif item.mileage < car.current_km:
                inspection_form.add_error("mileage", "A quilometragem é menor que a atual do veículo.")
            else:
                f.pickup_date = timezone.now()
                f.save()

                item.rental = f
                item.type = Inspection.Type.PICKUP
                item.performed_at = f.pickup_date
                item.save()

                booking.status = Reservation.Status.FULFILLED
                booking.save(update_fields=["status"])
                car.current_km = item.mileage
                car.save(update_fields=["current_km"])
                return redirect("rentals:list_rentals")

    template_name = "rentals/add_rental.html"
    context = {"form": form, "inspection_form": inspection_form}
    return render(request, template_name, context)

@login_required
def list_rentals(request: HttpRequest) -> HttpResponse:
    template_name = "rentals/list_rentals.html"
    rentals   = Rental.objects.select_related("reservation", "opened_by", "closed_by").all()
    context = {
        "rentals" : rentals,
    }
    return render(request, template_name, context)

@login_required
def edit_rental(request: HttpRequest, id: int) -> HttpResponse:
    rental = get_object_or_404(Rental, id = id)
    if request.method == "POST":
        form = RentalForm(request.POST, request.FILES, instance = rental)
        if form.is_valid():
            form.save()
            return redirect("rentals:list_rentals")

    template_name = "rentals/add_rental.html"
    form          = RentalForm(instance = rental)
    context       = {
        "form": form
    }
    return render(request, template_name, context)

@login_required
def delete_rental(request: HttpRequest, id: int) -> HttpResponse:
    rental = Rental.objects.get(id = id)
    rental.delete()
    return redirect("rentals:list_rentals")
