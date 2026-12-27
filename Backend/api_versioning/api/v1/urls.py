from django.urls import path
from .views import *

urlpatterns = [
    path("products/", v1ShowProducts.as_view(), name="product-list"),
]
