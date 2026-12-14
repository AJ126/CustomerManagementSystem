from django.shortcuts import render
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404, get_list_or_404
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework import mixins
from rest_framework import viewsets
from rest_framework.decorators import action
from customers.models import *
from customers.serializers import *

# Create your views here.
@api_view(['GET'])
def show_customer(request):
    qs = Customer.objects.all().values()
    return Response(list(qs), status=status.HTTP_200_OK)

@api_view(['GET', 'POST'])
def show_serializer_data(request):
    if request.method == 'GET':
        qs = Customer.objects.all()
        serializer = customCustomerSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        data = request.data
        serializer = customCustomerSerializer(data=data)
        # it is a short way to raise exception when user provide a invalid data
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'msg': 'Data Saved Successfully'}, status=status.HTTP_201_CREATED)

        # long way
    '''
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'Data Saved Successfully'}, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    '''

@api_view(['GET', 'POST'])
def show_serializer_fields(request):
    if request.method == 'GET':
        qs = fields_form_serializer_option_show.objects.all()
        serializer = fieldOptionSerializer(qs, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        data = request.data
        serializer = fieldOptionSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': 'Data Saved Successfully'}, status=status.HTTP_201_CREATED)
        return Response( serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_data(request, id):
    data = get_object_or_404(fields_form_serializer_option_show, id=id)
    serializer = fieldOptionSerializer(data, data=request.data)
    if serializer.is_valid(raise_exception=True):
        serializer.save()
        return Response(
        {'message': 'Customer updated successfully', 'customer': serializer.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_customer(request):
    qs = get_list_or_404(Customer)
    serializer = customCustomerModelSerializer(qs, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def show_book(request):
    qs = Book.objects.all()
    serializer = BookSerializer(qs, many=True)
    return Response(serializer.data) 

@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def profile(request):
    serializer = ProfileSerializer(data = request.data)
    if serializer.is_valid(raise_exception=True):
        serializer.save()
        return Response(
            {'message': 'File uploaded successfully', 'data': serializer.data }, 
            status=status.HTTP_201_CREATED
        )


class customerView(APIView):
    def get(self, request):
        qs = Customer.objects.all()
        serializer = customCustomerModelSerializer(qs, many = True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        serializer = customCustomerModelSerializer(data=data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'msg': 'Successfully saved data'}, status=status.HTTP_201_CREATED)

class customerDetailView(APIView):
    def get(self, request, id=None):
        if id is not None:
            qs = Customer.objects.get(id=id)
            serializer = customCustomerModelSerializer(qs)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response({'msg':'Id is invalid'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, id):
        qs = Customer.objects.get(id=id)
        serializer = customCustomerModelSerializer(qs, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({'msg':'Updated successfully'}, status=status.HTTP_200_OK)

    def patch(self, request, id):
        customer = self.get_object(id)
        serializer = customCustomerModelSerializer(customer, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, id):
        qs = Customer.objects.all()
        qs.delete()
        return Response({'msg':'deleted successfully'}, status=status.HTTP_200_OK)

# genericAPIView api
class customerAPI(generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

    def get(self, request):
        id = request.query_params.get('id', None)
        if id is not None:
            qs = Customer.objects.get(id=id)
            serializer = customCustomerModelSerializer(qs)
            return Response(serializer.data)
        else:
            qs = self.get_queryset()
            serializer = customCustomerModelSerializer(qs, many=True)
            return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

# mixin

class CustomerListCreateAPIView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class CustomerDetailAPIView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

# generic view
# GET all customers
# POST create a customer
class customerlistView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

    def get_queryset(self):
        return Customer.objects.filter(is_active=True)

    def perform_create(self, serializer):
        serializer.save()

# GET one customer
# PUT/PATCH update a customer
# DELETE a customer
class CustomerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer


# viewsets
class customerViewset(viewsets.ViewSet):
    def list(self, request):
        qs = Customer.objects.all()
        serializer = customCustomerModelSerializer(qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def retrieve(self, request, pk=None):
        if pk is not None:
            qs = Customer.objects.get(id=pk)
            serializer = customCustomerModelSerializer(qs)
            return Response(serializer.data, status=status.HTTP_200_OK)

# ModelViewset
class customerModelViewset(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

# customer read only
class customerReadViewset(viewsets.ReadOnlyModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

#genericViewset
class customerGenericViewset(
    viewsets.GenericViewSet, 
    mixins.ListModelMixin, 
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin

):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

# activate customer status
class CustomerCustomActions(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = customCustomerModelSerializer

    # Custom action for activating a customer
    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        customer = self.get_object()
        customer.is_active = True
        customer.save()
        return Response({"message": "Customer activated successfully"}, status=status.HTTP_200_OK)

    # Custom action for inactivating a customer
    @action(detail=True, methods=['post'])
    def inactivate(self, request, pk=None):
        customer = self.get_object()
        customer.is_active = False
        customer.save()
        return Response({"message": "Customer inactivated successfully"}, status=status.HTTP_200_OK)

    
    # Custom action for activate all customers
    @action(detail=False, methods=['post'], url_path='active-all')
    def activateAll(self, request):
        self.get_queryset().update(is_active=True)
        return Response({"message": "All customers activated successfully"}, status=status.HTTP_200_OK)

    # Custom action for in activate all customers
    @action(detail=False, methods=['post'], url_path='inactive-all')
    def inactivateAll(self, request):
        self.get_queryset().update(is_active=False)
        return Response({"message": "All customers deactivated successfully"}, status=status.HTTP_200_OK)

    # Custom action for getting active customers
    @action(detail=False,methods=['get'])
    def active_customers(self, request):
        customers = Customer.objects.filter(is_active=True)
        serializer = self.get_serializer(customers, many=True)
        return Response(serializer.data)