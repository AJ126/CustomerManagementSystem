from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from filters.models import *
from filters.serializers import *

# Create your views here.
# url: http://localhost:8000/filterapi/infos?city=ayodhya
class infoListAPIView(generics.ListAPIView):
    serializer_class = infoSerializer
    permission_classes = [permissions.AllowAny]
    def get_queryset(self):
        queryset = info.objects.all()
        city = self.request.query_params.get('city')
        if city:
            queryset = queryset.filter(address=city)
        return queryset

# filter records using django filters
# url: http://localhost:8000/filterapi/infoswithdjangofilter?address=ayodhya
# http://localhost:8000/filterapi/infoswithdjangofilter?address=ujjain
class infoFilterUsingDjangoFilter(generics.ListAPIView):
    queryset = info.objects.all()
    serializer_class = infoSerializer
    permission_classes = [permissions.AllowAny]
    filterset_fields = ['address', 'status']

# search filter api
# http://localhost:8000/filterapi/searchcustomer?search=shiv
class customerSerchApi(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    filter_backends = [SearchFilter]
    permission_classes = [permissions.AllowAny]
    search_fields = ['name', 'email', 'city']

# sorting customer
# url : http://localhost:8000/filterapi/customersort?ordering=name
class customerSort(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    filter_backends = [OrderingFilter]
    permission_classes = [permissions.AllowAny]
    ordering_fields = ['name', 'age', 'status']
    ordering = ['name']


# Combine filtering, searching and ordering
# filtering url : http://localhost:8000/filterapi/customerlist?city=Mumbai
# search url : http://localhost:8000/filterapi/customerlist?search=shiv
# ordering url : http://localhost:8000/filterapi/customerlist?ordering=name
# filtering & ordering url : http://localhost:8000/filterapi/customerlist?city=Mumbai&ordering=age
class CustomerListAPIView(generics.ListAPIView):
    queryset = newCustomer.objects.all()
    serializer_class = newCustomerSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
     # Filtering
    filterset_fields = ['city', 'status']
    # Searching
    search_fields = ['name', 'email']
    # Ordering
    ordering_fields = ['name', 'age', 'status']
    ordering = ['name']

