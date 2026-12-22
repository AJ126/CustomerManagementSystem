from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import generics
from relationship.models import *
from testing.serializers import *

# Create your views here.
def calculate_total(price, quantity):
    return price * quantity 

@api_view(["GET"])
def customer_list(request):
    return Response({"message": "Customer list API"})
    
# class based view
class CustomerView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        return Response({"message": "Customer details"})

#show and create view
class custoemrCreateListView(generics.ListCreateAPIView):
    queryset = OldCustomer.objects.all()
    serializer_class = CustomerSerialzier
    permission_classes = [AllowAny]

# get, update, delete customer
class custoemrGetUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = OldCustomer.objects.all()
    serializer_class = CustomerSerialzier
    permission_classes = [AllowAny]

