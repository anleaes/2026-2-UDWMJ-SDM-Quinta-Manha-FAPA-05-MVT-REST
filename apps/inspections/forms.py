from core.forms import BaseForm
from employees.models import Employee
from rentals.models import Rental

from .models import Inspection


class InspectionForm(BaseForm):
    class Meta:
        model = Inspection
        fields = ["employee", "mileage", "fuel_percentage", "notes", "photo"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["employee"].queryset = Employee.objects.filter(isactive=True)