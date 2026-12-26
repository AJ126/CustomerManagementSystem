from django.urls import *
from ORM_advance.views import *

urlpatterns = [
    path('testinfo', show_test.as_view(), name='testinfo'),
    path('customers', showCustomer.as_view(), name='customers'),
    path('listcustomers', CustomerListView.as_view(), name='listcustomers')
]
