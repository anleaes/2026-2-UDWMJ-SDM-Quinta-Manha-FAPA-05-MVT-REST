from rest_framework import viewsets
from cnhs.models    import CNH
from .serializers   import CNHSerializer

class CNHViewSet(viewsets.ModelViewSet):
    queryset = CNH.objects.all()
    serializer_class = CNHSerializer