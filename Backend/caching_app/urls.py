from django.urls import path
from caching_app.views import *

urlpatterns = [
    path('funproductlist', product_list, name='funproductlist'),
    path('productlist', ProductListAPIView.as_view(), name='productlist')
]
