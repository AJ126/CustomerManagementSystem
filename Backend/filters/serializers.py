from rest_framework import serializers
from filters.models import *

class infoSerializer(serializers.ModelSerializer):
    class Meta:
        model = info
        fields = '__all__'

class newCustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = newCustomer
        fields = '__all__'


