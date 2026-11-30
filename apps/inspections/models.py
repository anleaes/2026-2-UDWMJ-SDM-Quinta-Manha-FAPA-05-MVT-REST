from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator
from django.db import models
from django.utils import timezone

# Create your models here.


class Inspection(models.Model):
    
    rental = models.ForeignKey(
        "rentals.Rental", 
        on_delete=models.PROTECT,
        related_name="inspections", 
        verbose_name="Locação"
    )

    employee = models.ForeignKey(
        "employees.Employee", 
        on_delete=models.PROTECT,
        related_name="inspections", 
        verbose_name="Funcionário"
    )

    class Type(models.TextChoices):
            PICKUP = "RETIRADA", "Retirada"
            RETURN = "DEVOLUCAO", "Devolução"

    type = models.CharField(
        "Tipo",
        max_length=10,
        choices=Type.choices
    )

    performed_at = models.DateTimeField(
        "Realizada em",
        default=timezone.now
    )
