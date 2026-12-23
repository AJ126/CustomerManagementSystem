from rest_framework import serializers
from API_performance.models import *

class CustomerSerializer(serializers.ModelSerializer):

    class Meta:
        model = NewCustomer
        fields = '__all__'