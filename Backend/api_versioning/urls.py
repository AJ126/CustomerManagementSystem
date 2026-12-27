from django.urls import path, include
from api_versioning.views import *

urlpatterns = [
    path('v1/', include('api_versioning.api.v1.urls')),
    path('v2/', include('api_versioning.api.v2.urls')),
]
