from django.shortcuts import render
from django.core.cache import cache
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from ORM_advance.models import *
from caching_app.serializers import *
# Create your views here.

def product_list(request):
    products = cache.get("product_list")
    if products is None:
        products = list(Product.objects.values("id", "name"))
        cache.set("product_list_one", products, timeout=300)
    return JsonResponse({"products": products})


class ProductListAPIView(APIView):
    permission_classes =[permissions.AllowAny]
    def get(self, request):
        products = cache.get("product_list")
        if products is None:
            queryset = Product.objects.all()
            serializer = ProductSerializer(queryset, many=True)
            products = serializer.data
            cache.set("product_list", products, timeout=300)
        return Response(products)