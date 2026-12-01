from django import forms
from .models import Rental


class RentalForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ["reservation", "opened_by", "contract"]


class ContractForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ["contract"]


class ClosingForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = ["closed_by", "gas_fee", "damage_fee", "fees_justification"]