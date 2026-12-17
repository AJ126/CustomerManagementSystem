from django.urls import path
from pagination.views import *

urlpatterns = [
    path('numberpagination', customerNumberPagination.as_view(), name='numberpagination'),
    path('limitoffsetpagination', customerLimitOffsetPagination.as_view(), name='limitoffsetpagination'),
    path('cursorpagination', customerCursorPagination.as_view(), name='cursorpagination'),
    path('custompagination', customerCustomPagination.as_view(), name='custompagination'),
]
