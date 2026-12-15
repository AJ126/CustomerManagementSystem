from django.shortcuts import render
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework import viewsets
from rest_framework import filters
from rest_framework.validators import ValidationError
from rest_framework import mixins
from rest_framework import permissions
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

# RetrieveUpdateDestroyAPIView
class CustomerCustomDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    def get_queryset(self):
        return Customer.objects.filter(created_by=self.request.user)
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return customerSerializer
        return CustomerWriteSerializer
    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)
    def perform_destroy(self, instance):
        if instance.is_important:
            raise ValidationError("Important customers cannot be deleted.")
        instance.delete()

# Different serializers based on user roles
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    # Dynamic serializer for custom ViewSet actions
    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        customer = self.get_object()
        customer.is_active = True
        customer.save()
        serializer = self.get_serializer(customer)
        return Response(serializer.data)
    # Different serializers based on user roles
    def get_serializer_class(self):
        user = self.request.user
        if user.is_superuser:
            return CustomerAdminSerializer
        elif user.is_staff:
            return CustomerStaffSerializer
        return CustomerUserSerializer

# perform_create(), perform_update() and perform_destroy()
class CustomerListCreateAPIView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer

    # Customize object creation
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    # Customize object updates
    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)

    # Customize object deletion
    def perform_destroy(self, instance):
        if instance.is_important:
            raise ValidationError("Important customers cannot be deleted.")
        instance.delete()

    # soft delete
    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save(update_fields=['is_deleted'])

class CompanyCustomerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = customerSerializer
    lookup_url_kwarg = 'customer_id'
    def get_queryset(self):
        return Customer.objects.filter(company_id=self.kwargs['company_id'])

# return the activated customer & use this class any other class to get activat customer
class ActiveCustomerBaseAPIView(generics.GenericAPIView):
    serializer_class = customerSerializer
    def get_queryset(self):
        return Customer.objects.filter(is_active=True)

class ActiveCustomerListAPIView(ActiveCustomerBaseAPIView,mixins.ListModelMixin):
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

# dynamic permission classes
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            permission_classes = [permissions.IsAdminUser]
        else:
            permission_classes = [permissions.IsAuthenticated]
        return [permission() for permission in permission_classes]

