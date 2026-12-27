from rest_framework import serializers
from api_versioning.models import *


class ProductSerializerV2(serializers.ModelSerializer):
    product_name = serializers.CharField(source="name")
    class Meta:
        model = TestProduct
        fields = ["id", "product_name", "price",]