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

class ContractForm(BaseForm):
    class Meta:
        model = Rental
        fields = ["contract"]


class ClosingForm(BaseForm):
    class Meta:
        model = Rental
        fields = ["closed_by", "gas_fee", "damage_fee", "fees_justification"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["closed_by"].required = True
        self.fields["closed_by"].queryset = Employee.objects.filter(
            isactive=True
        ).exclude(pk=self.instance.opened_by_id)