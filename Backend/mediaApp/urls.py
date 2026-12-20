from django.urls import path
from mediaApp.views import *

urlpatterns = [
    path('uploaddocument', uploadDocument.as_view(), name='uploaddocument'),
    path('uploadfiles', MultipleFileUploadAPIView.as_view(), name='uploadfiles')
]
