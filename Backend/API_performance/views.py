from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from API_performance.serializers import *
from API_performance.models import *

# Create your views here.
class listCustomer(generics.ListAPIView):
    queryset = NewCustomer.objects.all()
    serializer_class = CustomerSerializer
    permission_classes = [permissions.AllowAny]