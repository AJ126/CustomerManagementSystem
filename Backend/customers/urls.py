from django.urls import path
from customers.views import *

urlpatterns =[
    path('getcustomers', show_customer, name='getcustomers')
]