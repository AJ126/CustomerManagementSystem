from django.urls import path
from testing.views import *

urlpatterns = [
    path('customers', custoemrCreateListView.as_view(), name='customers'),
    path('updatecustomer/<int:pk>/', custoemrGetUpdateDeleteView.as_view(), name='updatecustomer')
]
