from django.urls import path
from customers.views import *

urlpatterns =[
    path('getcustomers', show_customer, name='getcustomers'),
    path('serializercustomers', show_serializer_data, name='serializercustomers'),
    path('serializerfields', show_serializer_fields, name='serializerfields'),
    path('update_data/<int:id>/', update_data, name='update_data'),
    path('get_customer', get_customer, name='get_customer'),
    path('show_book', show_book, name='show_book'),
    path('profile', profile, name='profile'),
    path('customers', customerView.as_view(), name='customers'),
    path('customerDetailView/<int:id>', customerDetailView.as_view(), name='customerDetailView'),
    path('customerAPI', customerAPI.as_view(), name='customerAPI'),
    path('customerlistcreateapiview', CustomerListCreateAPIView.as_view(), name='customerlistcreateapiview'),
    path('customerdetailapiview/<int:pk>', CustomerDetailAPIView.as_view(), name='customerdetailapiview'),
    path('customerlist', customerlistView.as_view(), name='customerlistView'),
    path('customerdetails', CustomerDetailAPIView.as_view(), name='customerdetails')

]