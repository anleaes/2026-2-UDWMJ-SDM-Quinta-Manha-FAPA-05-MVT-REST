from core.forms import BaseForm
from .models import Rental

class RentalForm(BaseForm):

    class Meta:
        model   = Rental
        exclude = ()
