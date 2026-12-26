from rest_framework import serializers
from ORM_advance.models import *

class testSerializer(serializers.ModelSerializer):
    class Meta:
        model = Test
        fields = '__all__'

class testInfoSerializer(serializers.ModelSerializer):
    test_name = serializers.CharField(source='test.name', read_only=True)
    user_name = serializers.CharField(source='created_by', read_only=True)
    class Meta:
        model = testInfo
        fields = ['id', 'name', 'test_name', 'user_name']

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class CompanySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Company
        fields = '__all__'

class CustomerSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source='company.name', read_only=True)
    country_name = serializers.CharField(source='company.country.name', read_only=True)
    class Meta:
        model = Customer
        fields = ['id', 'name', 'company_name', 'country_name']

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'order_number']

class OrderCustomerSerializer(serializers.ModelSerializer):
    orders = OrderSerializer(many=True, read_only=True)
    class Meta:
        model = Customer
        fields = ['id', 'name', 'orders']