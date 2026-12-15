from django.urls import include, path
from rest_framework import routers
from views_app.views import *

router = routers.DefaultRouter()
router.register(r'customermodelviewset', customerModelViewSet, basename='customermodelviewset')
router.register(r'customserializerview', CustomerViewSet, basename='customserializerview')

urlpatterns = [
    path('', include(router.urls)),
    path('customerlist', customer_list, name='customerlist'),
    path('customerapiview', CustomerListAPIView.as_view(), name='customerapiview'),
    path('customergenericview', customerGenericListAPIView.as_view(), name='customergenericview'),
    path('customergenericapiview', customerGenericAPIView.as_view(), name='customergenericapiview'),
    path('customerfitler', CustomerListAPIView.as_view(), name='customerfitler'),
    path('userspecificcustomerlist', UserspecificCustomerView.as_view(), name='userspecificcustomerlist'),
    path('urlparamfiltercustomer/<str:status>', CustomerUrlPattrenFilterView.as_view(), name='urlparamfiltercustomer'),
    path('lookupfield/<str:email>', CustomerDetailAPIView.as_view(), name='lookupfield')
]
