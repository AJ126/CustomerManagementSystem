from rest_framework import authentication
from rest_framework.exceptions import AuthenticationFailed
from django.contrib.auth.models import User
import os

class customAPIKeyAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        api_key = request.headers.get('X-API-KEY') # custom HTTP header for api key
        if not api_key:
            return None
        expected_key = os.getenv('CUSTOM_API_KEY')
        if not expected_key or api_key != expected_key:
            raise AuthenticationFailed('Invalid API key')
        user = User.objects.get(username='akash')
        return (user, api_key)

    def authenticate_header(self, request):
        return 'X-API-KEY'
# api key : my-secret-api-key not real, its hardcoded api key for testing
        #return super().authenticate(request)