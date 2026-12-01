from django import forms
from .models import Inspection


class InspectionForm(forms.ModelForm):
    class Meta:
        model = Inspection
        fields = ["employee", "mileage", "fuel_percentage", "notes", "photo"]


class ReturnForm(forms.ModelForm):
    class Meta:
        model = Inspection
        fields = ["rental", "employee", "mileage", "fuel_percentage", "notes", "photo"]


class CorrectionForm(forms.ModelForm):
    class Meta:
        model = Inspection
        fields = ["notes", "photo"]