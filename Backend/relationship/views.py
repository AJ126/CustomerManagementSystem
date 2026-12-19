from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from relationship.models import *
from relationship.serializers import *

# Create your views here.
class ordersList(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]

class placeOrder(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.AllowAny]

class courseList(generics.ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.AllowAny]

# nested order serializer
class nestedOrderSerialzierView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderNestedSerializer
    permission_classes = [permissions.AllowAny]

# neste serializer with many to many field
class courseNesteSerialzierView(generics.ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseNestedSerializer
    permission_classes = [permissions.AllowAny]

# Reverse Relationships in Nested Serializers
class customerListView(generics.ListAPIView):
    queryset = OldCustomer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [permissions.AllowAny]

# create a customer records with multiuple phone numbers
class createCustomerWithPhoneNumber(generics.CreateAPIView):
    queryset = OldCustomer.objects.all()
    serializer_class = CustomerNestedSerializer
    permission_classes = [permissions.AllowAny]

#update a customer record with phone number
class updateCustomerWithPhoneNumber(generics.UpdateAPIView):
    queryset = OldCustomer.objects.all()
    serializer_class = CustomerNestedSerializer
    permission_classes = [permissions.AllowAny]


#show orders with order details
class orderListWithDetails(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderDetailSerializer
    permission_classes = [permissions.AllowAny]

# complex view show, customer -> orders, products -> prodcut category -> orderitems
class CustomerDetailAPIView(generics.ListAPIView):
    queryset = OldCustomer.objects.prefetch_related('orders__items__product__category')
    serializer_class = CustomerComplexSerializer
    permission_classes = [permissions.AllowAny]

# create complex data customer --> order --> order item
class CustomerCreateComplexAPIView(generics.CreateAPIView):
    queryset = OldCustomer.objects.prefetch_related('orders__items__product__category')
    serializer_class = CustomerCreateSerializer
    permission_classes = [permissions.AllowAny]

class CustomerDetailUpdateAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = OldCustomer.objects.prefetch_related('orders__items__product__category')
    serializer_class = OrderUpdateSerializer
    permission_classes = [permissions.AllowAny]