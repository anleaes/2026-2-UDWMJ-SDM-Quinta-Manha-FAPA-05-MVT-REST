from rest_framework                 import viewsets
from brands.models                  import Brand
from .serializers                   import BrandSerializer
from rest_framework.permissions     import IsAuthenticated
from rest_framework.authentication  import TokenAuthentication

class BrandViewSet(viewsets.ModelViewSet):
    queryset                = Brand.objects.all()
    serializer_class        = BrandSerializer
    authentication_classes  = [TokenAuthentication]
    permission_classes      = [IsAuthenticated]  