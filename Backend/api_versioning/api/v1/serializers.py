from rest_framework import serializers
from api_versioning.models import *


class ProductSerializerV1(serializers.ModelSerializer):
    class Meta:
        model = TestProduct
        fields = ["id", "name", "price",]