from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
# Create your views here.
# Access the API Version Inside a View
class VersionAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        return Response({"version": request.version})

# Query Parameter Versioning
# url : GET http://localhost:8000/versionapi/products?version=v2
# url: GET http://localhost:8000/versionapi/products?version=v2
class QueryVersionAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    def get(self, request):
        return Response({"version": request.version})