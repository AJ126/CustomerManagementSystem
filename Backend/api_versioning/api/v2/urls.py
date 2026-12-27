from django.urls import path
from .views import *

urlpatterns = [
    path("products/", v2ShowProducts.as_view(), name="product-list"),
]