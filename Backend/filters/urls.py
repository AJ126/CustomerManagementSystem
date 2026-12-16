from django.urls import path
from filters.views import *

urlpatterns = [
    path('infos', infoListAPIView.as_view(), name='infos'),
    path('infoswithdjangofilter', infoFilterUsingDjangoFilter.as_view(), name ='infoswithdjangofilter'),
    path('searchcustomer', customerSerchApi.as_view(), name='searchcustomer'),
    path('customersort', customerSort.as_view(), name='customersort'),
    path('customerlist', CustomerListAPIView.as_view(), name='customerlist')
]
