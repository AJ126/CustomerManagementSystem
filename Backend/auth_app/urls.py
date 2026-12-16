from django.urls import path
from auth_app.views import *

urlpatterns = [
    path('customerapiview', CustomerAPIView.as_view(), name='customerapiview'),
    path('customerlist', CustomerListAPIView.as_view(), name='customerlist'),
    path('customerdelete', CustomerDeleteAPIView.as_view(), name='customerdelete'),
    path('viewscrftoken', csrf_token_view, name='viewscrftoken'),
    path('login_view', login_view, name='login_view'),
    path('customerbasicauthview', CustomerBasicAuthView.as_view(), name='customerbasicauthview'),
    path('customertokenview', customerTokenView.as_view(), name='customertokenview'),
    path('logout', LogoutAPIView.as_view(), name='logout'),
    path('customauthentication', CustomerCustomAuthListAPIView.as_view(), name='customauthentication'),
    path('customerpermissionview', CustomerPermissionView.as_view(), name='customerpermissionview'),
    path('register', RegistrationAPIView.as_view(), name='register'),
    path('adminviewpermission', AdminCustomerAPIView.as_view(), name='adminviewpermission'),
    path('isauthandreadonlypermission', CustomerListCreateAPIView.as_view(), name='isauthandreadonlypermission'),
    path('customerwithstaffpermission', CustomerListCreateView.as_view, name='customerwithstaffpermission'),
    path('customerdetailwithstaffpermission/<int:pk>/', CustomerDetailAPIView.as_view, name='customerdetailwithstaffpermission'),
    path('customerownerview/<int:pk>/', CustomerOwnerView.as_view(), name='customerownerview'),
    path('customerlistwithjwttoken', CustomerListWithJWTAPIView.as_view(), name='customerlistwithjwttoken'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
]
