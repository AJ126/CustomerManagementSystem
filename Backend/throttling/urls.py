from django.urls import path
from throttling.views import *

urlpatterns = [
    path('search', PublicProductAPIView.as_view(), name='search'),
    path('thorttle', PublicSearchAPIView.as_view(), name='thorttle'),
    path('otpthrottle', SendOTPAPIView.as_view(), name='otpthrottle'),
    path('subscription', ProductListAPIView.as_view(), name='subscription')
]
