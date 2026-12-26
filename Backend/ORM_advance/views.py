from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from rest_framework.response import Response
from ORM_advance.models import *
from ORM_advance.serializers import *

# Create your views here.
# multiple relation
class show_test(generics.ListAPIView):
    queryset = testInfo.objects.select_related('test', 'created_by')
    serializer_class = testInfoSerializer
    permission_classes = [permissions.AllowAny]

# nested relationship
class showCustomer(generics.ListAPIView):
    queryset = Customer.objects.select_related('company__country')
    serializer_class = CustomerSerializer
    permission_classes = [permissions.AllowAny]

class CustomerListView(generics.ListAPIView):
    queryset = Customer.objects.prefetch_related('orders')
    serializer_class = OrderCustomerSerializer
    permission_classes = [permissions.AllowAny]