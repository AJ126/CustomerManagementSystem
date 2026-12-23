from django.urls import path
from API_performance.views import *

urlpatterns = [
    path('customers', listCustomer.as_view(), name='customers')
]
