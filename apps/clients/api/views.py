from rest_framework import viewsets
from clients.models import Client
from .serializers   import ClientSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class ClientViewSet(viewsets.ModelViewSet):
    queryset         = Client.objects.all()
    serializer_class = ClientSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]