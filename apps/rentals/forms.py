from core.forms import BaseForm
from .models import Rental

class rentalForm(BaseForm):

    class Meta:
        model   = Rental
        exclude = ()
