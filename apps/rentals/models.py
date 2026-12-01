from django.db import models
from employees.models import Employee
from reservations.models import Reservation
from django.utils import timezone

# Create your models here.

class Rental(models.Model):
    pickup_date = models.DateTimeField(
        "Retirada", default=timezone.now, editable=False
    )
    return_date = models.DateTimeField(
        "Devolução", null=True, blank=True, editable=False
    )

    gas_fee = models.FloatField("Taxa de Combustível", null=True, blank=True, default=0.0)

    damage_fee = models.FloatField("Taxa de Avarias", null=True, blank=True, default=0.0)

    fees_justification = models.TextField("Justificativas das Taxas", max_length=200)

    final_cost = models.FloatField("Valor Final", null=True, blank=True, default=0.0)
    

    status = models.CharField("Status", max_length=3, choices=[
        ("CON", "Confirmada"),
        ("CAN", "Cancelada"),
        ("ATE", "Atendida") 
        ])

    contract = models.FileField("Contrato", upload_to="contracts/", null=True, blank=True)

    opened_by = models.ForeignKey(
        Employee,
        verbose_name = "Aberto por",
        on_delete=models.PROTECT,
        related_name="pending_rentals"
    )

    closed_by = models.ForeignKey(
        Employee,
        verbose_name="Encerrado Por",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="finished_rentals",
    )
    reservation = models.OneToOneField(
        Reservation,
        verbose_name="Reserva",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "Locação"
        verbose_name_plural = "Locações"
        ordering = ["id"]

    def __str__(self):
        return f"{self.reservation} - {self.opened_by}"

