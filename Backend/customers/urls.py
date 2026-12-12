from django.urls import path
from customers.views import *

urlpatterns =[
    path('getcustomers', show_customer, name='getcustomers'),
    path('serializercustomers', show_serializer_data, name='serializercustomers'),
    path('serializerfields', show_serializer_fields, name='serializerfields'),
    path('update_data/<int:id>/', update_data, name='update_data'),
]