from rest_framework import serializers
from relationship.models import *

class CustomerSerialzier(serializers.ModelSerializer):
    class Meta:
        model = OldCustomer
        fields = '__all__'