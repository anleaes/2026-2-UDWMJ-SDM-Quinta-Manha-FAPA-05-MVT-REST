from core.forms import BaseForm
from employees.models import Employee
from reservations.models import Reservation

from .models import Rental


class RentalForm(BaseForm):
    class Meta:
        model = Rental
        fields = ["reservation", "opened_by", "contract"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["reservation"].queryset = Reservation.objects.filter(
            status=Reservation.Status.CONFIRMED,
            rental__isnull=True,
        )
        self.fields["opened_by"].queryset = Employee.objects.filter(isactive=True)