from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import *
from api_versioning.models import *

class v1ShowProducts(generics.ListAPIView):
    queryset = TestProduct.objects.all()
    serializer_class = ProductSerializerV1
    permission_classes = [AllowAny]
