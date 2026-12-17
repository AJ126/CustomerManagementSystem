from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from filters.models import *
from filters.serializers import *
from pagination.pagination import *
# Create your views here.

# number pagination
# http://localhost:8000/paginationapi/numberpagination
# if we add page_size_query_param in our cusotm pagination then only below link work
# http://localhost:8000/paginationapi/numberpagination?page=2&page_size=10
class customerNumberPagination(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = CustomerPagination

# limit offset pagination
# url : http://localhost:8000/paginationapi/limitoffsetpagination?limit=5&offset=2
class customerLimitOffsetPagination(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = customLimitOffsetPagination

# cursor pagination
class customerCursorPagination(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = customCursorPagination

# Use custom create pagination by using BasePagination
# http://localhost:8000/paginationapi/custompagination?page=1&page_size=10
class customerCustomPagination(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = SimpleCustomPagination