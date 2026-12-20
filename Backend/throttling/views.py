from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework import permissions
from throttling.throttles import OTPThrottle, SubscriptionThrottle

# Create your views here.
# using common throttling
class PublicProductAPIView(APIView):
    permission_classes =[permissions.AllowAny]
    def get(self, request):
        return Response({"message": "Products fetched successfully"})

# using view specific throttling
class PublicSearchAPIView(APIView):
    throttle_classes = [AnonRateThrottle]
    permission_classes =[permissions.AllowAny]
    def get(self, request):
        return Response({ "message": "Search completed successfully"})

# OTP
class SendOTPAPIView(APIView):
    throttle_classes = [OTPThrottle]
    permission_classes =[permissions.AllowAny]
    def post(self, request):
        return Response({"message": "OTP sent successfully"})

# subscription
class ProductListAPIView(APIView):
    throttle_classes = [SubscriptionThrottle]
    permission_classes =[permissions.AllowAny]
    def get(self, request):
        return Response({"message": "Products fetched successfully"})