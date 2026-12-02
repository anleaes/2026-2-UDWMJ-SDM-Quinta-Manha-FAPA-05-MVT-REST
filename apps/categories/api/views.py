from rest_framework                 import viewsets
from categories.models              import Category
from .serializers                   import CategorySerializer
from rest_framework.permissions     import IsAuthenticated
from rest_framework.authentication  import TokenAuthentication
class CategoryViewSet(viewsets.ModelViewSet):
    queryset                = Category.objects.all()
    serializer_class        = CategorySerializer
    authentication_classes  = [TokenAuthentication]
    permission_classes      = [IsAuthenticated]
