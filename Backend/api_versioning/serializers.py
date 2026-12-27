from rest_framework import serializers
from api_versioning.models import *

class TestProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestProduct
        fields = '__all__'