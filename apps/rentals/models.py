from django.db import models
from employees.models import Employee
from reservations.models import Reservation
from django.utils import timezone
from django.core.validators import MinValueValidator

# Create your models here.

class Rental(models.Model):
    pickup_date = models.DateTimeField(
        "Retirada", default=timezone.now, editable=False
    )
    return_date = models.DateTimeField(
        "Devolução", null=True, blank=True, editable=False
    )

    gas_fee = models.DecimalField(
        "Taxa de combustível", max_digits=10, decimal_places=2,
        default=0, validators=[MinValueValidator(0)],
    )
    damage_fee = models.DecimalField(
        "Taxa de avarias", max_digits=10, decimal_places=2,
        default=0, validators=[MinValueValidator(0)],
    )
    fees_justification = models.TextField(
        "Justificativa das taxas", max_length=200, blank=True
    )
    final_cost = models.DecimalField(
        "Valor final", max_digits=12, decimal_places=2,
        null=True, blank=True, editable=False,
    )
    

    class Status(models.TextChoices):
        OPEN = "CON", "Aberta"
        CLOSED = "ATE", "Encerrada"
        CANCELLED = "CAN", "Cancelada"

    status = models.CharField(
        "Status", max_length=3, choices=Status.choices,
        default=Status.OPEN, editable=False,
    )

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

