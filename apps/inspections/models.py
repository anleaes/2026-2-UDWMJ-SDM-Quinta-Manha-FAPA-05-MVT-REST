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

    mileafe = models.PositiveIntegerField("Quilometragem")
    fuel_percentage = models.PositiveIntegerField(
        "Combustível (%)",
        validators=[MaxValueValidator(100)]
    )
    notes = models.TextField("Observações")
    photo = models.ImageField(
        "Fotos",
        upload_to="inspections/"
    )

    class Meta:
        verbose_name = "Vistoria"
        verbose_name_plural = "Vistorias"
        ordering = ["-performed_at", "-id"]
        constraints = [
            models.UniqueConstraint(
                fields=["rental", "type"],
                name="insp_rental_type_uq"
            )
        ]
    def __str__(self):
        return f"{self.get_type_display()} - Locação {self.rental_id}" 
