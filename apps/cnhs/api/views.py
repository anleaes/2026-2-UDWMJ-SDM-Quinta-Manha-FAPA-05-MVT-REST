from rest_framework import viewsets
from cnhs.models    import CNH
from .serializers   import CNHSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions    import IsAuthenticated

class CNHViewSet(viewsets.ModelViewSet):
    queryset = CNH.objects.all()
    serializer_class = CNHSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]