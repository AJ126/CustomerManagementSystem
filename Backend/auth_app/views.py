from django.shortcuts import render
from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from rest_framework import authentication
from rest_framework import generics
from rest_framework import status
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
import json
from customers.models import *
from views_app.serializers import *
from auth_app.authentication import *
from auth_app.permissions import *

# Create your views here.
# permission check
class CustomerAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response({"message": "Welcome to Customer API"})

# API for authenticated users
class CustomerListAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response({"message": "Welcome to Customer List API", "user": request.user.username})

# API for admin users only
class CustomerDeleteAPIView(APIView):
    permission_classes = [permissions.IsAdminUser]
    def delete(self, request):
        return Response({"message": "Customer deleted successfully"})

#django view using csrf cookie
@ensure_csrf_cookie
def csrf_token_view(request):
    return JsonResponse({'message': 'CSRF cookie set'})

def login_view(request):
    data = json.loads(request.body)
    user = authenticate(request, username=data['username'], password=data['password'])
    if user is not None:
        login(request, user)
        return JsonResponse({'message': 'Login successful'})
    return JsonResponse({'message': 'Invalid credentials'}, status=400)

#basicAuthentication
class CustomerBasicAuthView(APIView):
	authentication_classes = [authentication.BasicAuthentication]
	permission_classes = [permissions.IsAuthenticated]
	def get(self, request):
		return Response({'username': request.user.username, 'email': request.user.email, 'message': 'Welcome to Customer API'})

# TokenAuthentication
class customerTokenView(generics.ListAPIView):
     authentication_classes = [authentication.TokenAuthentication]
     permission_classes = [permissions.IsAuthenticated]
     queryset = Customer.objects.all()
     serializer_class = customerSerializer

     def list(self, request, *args, **kwargs):
        print(request.user)
        print(request.auth)
        return super().list(request, *args, **kwargs)

# remove or delete the toekn after user logout
class LogoutAPIView(APIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        request.user.auth_token.delete()
        return Response({'message': 'Successfully logged out.'}, status=status.HTTP_200_OK)

# custom api key validation
class CustomerCustomAuthListAPIView(APIView):
    authentication_classes = [customAPIKeyAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        customers = Customer.objects.all()
        serializer = customerSerializer(customers, many=True)
        return Response(serializer.data)

# custom permission
class CustomerPermissionView(APIView):
    permission_classes = [IsAdminUserCustom]
    def get(self, request):
        return Response({'message': 'Admin can access this API'})

# only staff ad add, update, and delete, other user only can see  the data
class CustomerListCreateView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    permission_classes = [ReadOnlyOrStaffPermission]


class CustomerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    permission_classes = [ReadOnlyOrStaffPermission]

# has_object_permission() method to check owner of the record
class CustomerOwnerView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerPermission]

# Registration 
class RegistrationAPIView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        if not username or not password:
            return Response({'error': 'Username and password are required'}, status=status.HTTP_400_BAD_REQUEST)
        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists'},status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=username, password=password)
        return Response(
            {
                'message': 'User registered successfully',
                'username': user.username
            },
            status=status.HTTP_201_CREATED
        )

# is admin user permission
class AdminCustomerAPIView(APIView):
    permission_classes = [permissions.IsAdminUser]
    def get(self, request):
        return Response({"message": "Welcome, Admin!"})

# IsAuthenticatedOrReadOnly permission
class CustomerListCreateAPIView(generics.ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

# JWT token view
class CustomerListWithJWTAPIView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = customerSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

# secure logout for jwt token
class LogoutAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        refresh_token = request.data.get('refresh')
        if not refresh_token:
            return Response({'error': 'Refresh token is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            token = RefreshToken(refresh_token)
            # Check whether the token belongs to the logged-in user
            if str(token['user_id']) != str(request.user.pk):
                return Response({'error': 'This token does not belong to this user'}, status=status.HTTP_403_FORBIDDEN)
            # Blacklist the Refresh Token
            token.blacklist()
            return Response({'message': 'Logout successful'}, status=status.HTTP_205_RESET_CONTENT)
        except TokenError:
            return Response({'error': 'Invalid or expired refresh token'}, status=status.HTTP_400_BAD_REQUEST)