from django.db        import models
from employees.models import Employee
from rentals.models   import Rental

# Create your models here.
class Payment(models.Model):
    cost       = models.FloatField("Valor", null = True, blank = True, default = 0.0)
    type       = models.CharField("Forma", max_length = 3, choices = [
        ("PIX", "Pix"),
        ("CAR", "Cartão"),
        ("DIN", "Dinheiro"),
    ])
    status     = models.CharField("Status", max_length = 3, choices = [
        ("CON", "Confirmado"),
        ("CAN", "Cancelado"),
        ("REE", "Reembolsado"),
        ("AND", "Em Andamento"),
    ])
    created_at = models.DateField("Registrado Em", auto_now_add = True)
    approved   = models.DateField("Confirmado Em", auto_now = False, auto_now_add = False, null = True, blank = True)
    receipt    = models.FileField("Comprovante", upload_to = "receipts/", null = True, blank = True)
    employee   = models.ForeignKey(Employee, on_delete = models.CASCADE, verbose_name = "Responsável")
    rental     = models.ForeignKey(Rental, on_delete = models.CASCADE, verbose_name = "Locação")

    class Meta:
        verbose_name        = "Pagamento"
        verbose_name_plural = "Pagamentos"
        ordering            = [ "id" ]

    def __str__(self):
        return f"{self.created_at}"
