from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework import viewsets
from rest_framework import filters
from customers.models import *
from views_app.serializers import *

# Create your views here.
#Function-Based View (FBV)
'''
When is FBV useful?
    - Small APIs.
    - Simple custom operations.
    - Dashboard statistics.
    - APIs where you prefer writing logic directly inside a function.
'''
@api_view(['GET'])
def customer_list(request):
    customers = Customer.objects.all()
    serializer = customerSerializer(customers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


# APIView (CBV)
'''
When is APIView useful?
    - When you want more control over request handling.
    - When different HTTP methods need different business logic.
    - When your API has custom behavior that doesn't fit standard CRUD operations.
'''
class CustomerListAPIView(APIView):
    def get(self, request):
        customers = Customer.objects.all()
        serializer = customerSerializer(customers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

#GenericAPIView with filter
class customerGenericAPIView(generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'email', 'phone', 'address']
    def get(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

# Concrete Generic View
'''
When is ListAPIView useful?
    When you want standard API operations with less code.
'''
class customerGenericListAPIView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer

# ModelViewSet
'''
When is ModelViewSet useful?
    When you want complete CRUD functionality for a resource and want a router to generate the URLs.
'''
class customerModelViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer

# Dynamic filtering using multiple query parameters
class CustomerListAPIView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    def get_queryset(self):
        queryset = super().get_queryset()
        is_active = self.request.query_params.get('is_active')
        name = self.request.query_params.get('name')
        email = self.request.query_params.get('email')
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        if name:
            queryset = queryset.filter(name__icontains=name)

        if email:
            queryset = queryset.filter(email__icontains=email)
        return queryset

# Filtering records using the logged-in user
class UserspecificCustomerView(generics.ListAPIView):
		serializer_class = customerSerializer
		def get_queryset(self):
			return Customer.objects.filter(created_by=self.request.user)

# Filtering using URL parameters
class CustomerUrlPattrenFilterView(generics.ListAPIView):
    serializer_class = customerSerializer
    def get_queryset(self):
        status = self.kwargs.get('status')
        if status == 'active':
            return Customer.objects.filter(is_active=True)
        elif status == 'inactive':
            return Customer.objects.filter(is_active=False)
        return Customer.objects.none()

# use specific serializer using Dictionary mapping
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    serializer_action_classes = {
        'list': CustomerListSerializer,
        'retrieve': customerSerializer,
        'create': CustomerWriteSerializer,
        'update': CustomerWriteSerializer,
        'partial_update': CustomerWriteSerializer,
    }

    def get_serializer_class(self):
        return self.serializer_action_classes.get(self.action, self.serializer_class)

# lookup field insted of get record by id now get record my email because we define lookup field
class CustomerDetailAPIView(generics.RetrieveAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    lookup_field = 'email'