from django.urls import path
from relationship.views import *

urlpatterns = [
    path('orderlist', ordersList.as_view(), name='orderlist'),
    path('placeorder', placeOrder.as_view(), name='placeorder'),
    path('courselist', courseList.as_view(), name='courselist'),
    path('nesteorderview', nestedOrderSerialzierView.as_view(), name='nesteorderview'),
    path('nestedCourse', courseNesteSerialzierView.as_view(), name='nestedCourse'),
    path('customerlist', customerListView.as_view(), name='customerlist'),
    path('createcustomer', createCustomerWithPhoneNumber.as_view(), name='createcustomer'),
    path('customer/<int:pk>/update', updateCustomerWithPhoneNumber.as_view(), name='update'),
    path('orderdetails', orderListWithDetails.as_view(), name='orderdetails'),
    path('customerdetails', CustomerDetailAPIView.as_view(), name='customerdetails'),
    path('customercreate', CustomerCreateComplexAPIView.as_view(), name='customercreate'),
    path('customer/<int:pk>/order', CustomerDetailUpdateAPIView.as_view(), name='customer')
]
