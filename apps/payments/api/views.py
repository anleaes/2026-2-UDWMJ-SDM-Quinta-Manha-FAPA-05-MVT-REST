from rest_framework                import viewsets
from payments.models               import Payment
from .serializers                  import PaymentSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class PaymentViewSet(viewsets.ModelViewSet):
    queryset               = Payment.objects.all()
    serializer_class       = PaymentSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes     = [IsAuthenticated]
