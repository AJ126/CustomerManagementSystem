from rest_framework import serializers
from django.db import transaction
from relationship.models import *

class OrderSerializer(serializers.ModelSerializer):
    # customer = serializers.PrimaryKeyRelatedField(queryset=OldCustomer.objects.all())
    customer = serializers.SlugRelatedField(queryset=OldCustomer.objects.all(), slug_field='username')

    product = serializers.StringRelatedField(many=True)
    '''
    only activated customer are allowed
    customer = serializers.PrimaryKeyRelatedField(queryset=OldCustomer.objects.filter(is_active=True))
    '''
    class Meta:
        model = Order
        fields = '__all__'


class CourseSerializer(serializers.ModelSerializer):
    # students = serializers.PrimaryKeyRelatedField(queryset=Student.objects.all(), many=True)
    students = serializers.SlugRelatedField(queryset=Student.objects.all(), slug_field='name', many=True)
    class Meta:
        model = Course
        fields = '__all__'

# nested serializer
class OldCustomerSerialzier(serializers.ModelSerializer):
    class Meta:
        model = OldCustomer
        fields = '__all__'

class OrderNestedSerializer(serializers.ModelSerializer):
    customer = OldCustomerSerialzier()
    product = serializers.StringRelatedField(many=True)
    class Meta:
        model = Order
        fields = '__all__'

# neste serializer with many to many field
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class CourseNestedSerializer(serializers.ModelSerializer):
    students = StudentSerializer(many=True, read_only=True)
    class Meta:
        model = Course
        fields = '__all__'

# Reverse Relationships in Nested Serializers
class OrderReverseNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'order_number', 'amount']

class CustomerSerializer(serializers.ModelSerializer):
    orders = OrderSerializer(many=True, read_only=True)
    class Meta:
        model = OldCustomer
        fields = '__all__'

# writeable nested serializer
class PhoneNumberSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(required=False)
    class Meta:
        model = PhoneNumber
        fields = ['id', 'number', 'label']

class CustomerNestedSerializer(serializers.ModelSerializer):
    phone_numbers = PhoneNumberSerializer(many=True)
    class Meta:
        model = OldCustomer
        fields = ['id', 'name', 'email', 'phone_numbers']
    # create customer and phone numbers
    def create(self, validated_data):
        phone_numbers_data = validated_data.pop('phone_numbers')
        with transaction.atomic():
            customer = OldCustomer.objects.create(**validated_data)
            for phone_data in phone_numbers_data:
                PhoneNumber.objects.create(customer=customer, **phone_data)
        return customer

    # update custoemr and phone numbers
    def update(self, instance, validated_data):
        phone_numbers_data = validated_data.pop('phone_numbers', None)
        with transaction.atomic():
            # Update customer fields
            for attr, value in validated_data.items():
                setattr(instance, attr, value)
            instance.save()
            # Update or create phone numbers
            if phone_numbers_data is not None:
                for phone_data in phone_numbers_data:
                    phone_id = phone_data.pop('id', None)
                    if phone_id:
                        phone = instance.phone_numbers.filter(id=phone_id).first()
                        if phone is None:
                            raise serializers.ValidationError({'phone_numbers': (f'Phone number ID {phone_id} ''does not belong to this customer.')})
                        for attr, value in phone_data.items():
                            setattr(phone, attr, value)
                        phone.save()
                    else:
                        PhoneNumber.objects.create(customer=instance, **phone_data)
        return instance


#show oders with oder details
class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'unit_price']

class OrderDetailSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ['id', 'customer', 'order_number', 'amount', 'items']

# Complex Nested Relationships
# Show customer, orders, products, product category, orderitems 
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'category']

class OrderItemComplexSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'unit_price']

class OrderComplexSerializer(serializers.ModelSerializer):
    items = OrderItemComplexSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ['id', 'customer', 'order_number', 'items', 'amount']

class CustomerComplexSerializer(serializers.ModelSerializer):
    orders = OrderComplexSerializer(many=True, read_only=True)
    class Meta:
        model = OldCustomer
        fields = ['id', 'name', 'email', 'orders']

# create complex data customer --> order --> order item
class OrderItemInputSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['product', 'quantity']

class OrderInputSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True)
    class Meta:
        model = Order
        fields = ['items']

class CustomerCreateSerializer(serializers.ModelSerializer):
    orders = OrderInputSerializer(many=True)
    class Meta:
        model = OldCustomer
        fields = ['id', 'name', 'email', 'orders']

    def create(self, validated_data):
        orders_data = validated_data.pop('orders')
        with transaction.atomic():
            customer = OldCustomer.objects.create(**validated_data)
            for order_data in orders_data:
                items_data = order_data.pop('items')
                order = Order.objects.create(customer=customer)
                for item_data in items_data:
                    product = item_data['product']
                    OrderItem.objects.create(order=order, product=product, quantity=item_data['quantity'], unit_price=product.price)
        return customer


# update completex data
class OrderUpdateSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True)
    class Meta:
        model = Order
        fields = ['id', 'items']
    def update(self, instance, validated_data):
        items_data = validated_data.pop('items')
        with transaction.atomic():
            # Remove existing order items
            instance.items.all().delete()
            # Create the new order items
            for item_data in items_data:
                product = item_data['product']
                OrderItem.objects.create(order=instance, product=product, quantity=item_data['quantity'], unit_price=product.price)
        return instance