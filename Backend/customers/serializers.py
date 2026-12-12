from rest_framework import serializers
from customers.models import *
from django.contrib.auth.hashers import make_password

class customCustomerSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=15)
    address = serializers.CharField()
    is_active = serializers.BooleanField()
    created_at = serializers.DateTimeField()

    def create(self, validated_data):
        return Customer.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.email = validated_data.get('email', instance.email)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.address = validated_data.get('address', instance.address)
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.save()
        return instance

# show all serialzier fields options
class fieldOptionSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(required=True)
    # write_only=True hides the field from output; it does not hash or securely store a password by itself.
    password = serializers.CharField(write_only=True)
    is_active = serializers.BooleanField(default = True)
    phone = serializers.CharField(allow_null = True)
    info = serializers.CharField(allow_blank = True)
    number = serializers.DecimalField(max_digits=10, decimal_places=2)
    dropdown = serializers.ChoiceField(choices= [
        ('info', 'Info'),
        ('test', 'Test'),
        ('demo', 'Demo'),
        ('value', 'Value')
        ]
    )
    experience = serializers.IntegerField()
    # DRF looks for a method named get_fieldname.
    experience_level = serializers.SerializerMethodField()
    def get_experience_level(self, obj):
        if obj.experience >= 5:
            return 'Senior Developer'
        elif obj.experience >= 2:
            return 'Mid-Level Developer'
        return 'Junior Developer'

    '''We use serializers.Serializer, in this serializer we can not use below commented create 
        method tis method is used when we use serializers.ModelSerializer
    '''
    # create records
    # def create(self, validated_data):
    #     return super().create(validated_data)

    '''this method is used to create database records when we use serializers.Serializer'''
    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return fields_form_serializer_option_show.objects.create(**validated_data)

    # its used when we user serializer.ModelSerializer 
    # def update(self, instance, validated_data):
    #     return super().update(instance, validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.password = validated_data.get('password', instance.password)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.is_active = validated_data.get('is_active', instance.is_active)
        instance.info = validated_data.get('info', instance.info)
        instance.number = validated_data.get('number', instance.number)
        instance.dropdown = validated_data.get('dropdown', instance.dropdown)
        instance.save()  
        return instance


# model serializer changes
class customCustomerModelSerializer(serializers.ModelSerializer):
    display_name = serializers.SerializerMethodField()
    class Meta:
        model = Customer
        fields = ['id', 'name', 'display_name', 'email', 'phone', 'address', 'is_active']
        extra_kwargs = {
            'name': {'required': True, 'max_length': 100},
            'email': {'required': True},
            'phone': {'required': True}
        }
        # using extra_kwargs we can customize or add validation on fields
        read_only_fields = ['id', 'created_at']

    def get_display_name(self, obj):
        return f"Customer: {obj.name}"

class BookSerializer(serializers.ModelSerializer):
    #author = serializers.PrimaryKeyRelatedField(queryset=Author.objects.all())
    # 
    author = serializers.StringRelatedField()
    class Meta:
        model = Book
        fields = '__all__'

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    courses = CourseSerializer(many=True, read_only=True)
    class Meta:
        model = Student
        fields = '__all__'