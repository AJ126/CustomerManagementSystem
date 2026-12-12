from django.db import models

# Create your models here.
from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class fields_form_serializer_option_show(models.Model):
    choices_fields = [
        ('info', 'Info'),
        ('test', 'Test'),
        ('demo', 'Demo'),
        ('value', 'Value')
    ]
    name = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    phone = models.CharField(max_length=15)
    info = models.CharField(max_length=100)
    number = models.DecimalField()
    dropdown = models.CharField(max_length=5, choices=choices_fields)
    experience = models.IntegerField()
    experience_level = models.CharField()