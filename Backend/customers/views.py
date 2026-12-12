from django.shortcuts import render
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404, get_list_or_404
from rest_framework.parsers import MultiPartParser, FormParser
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
