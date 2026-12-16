from django.db import models
from django.contrib.auth.models import User
from views_app.models import *

# Create your models here.

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    company_id = models.ForeignKey(company, on_delete=models.PROTECT, related_name='customer')
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='customers')
    updated_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='updated_customers')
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

#one to many using foreign key
class Author(models.Model):
    name = models.CharField(max_length=100)
    info = models.CharField(max_length=100, default="")
    email = models.EmailField()
    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    def __str__(self):
        return self.title

# one to one 
class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE, related_name='profile')
    profile_image = models.ImageField(null=True, blank=True)
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=200)


# Many to Many
class Course(models.Model):
    name = models.CharField(max_length=100)

class Student(models.Model):
    name = models.CharField(max_length=100)
    courses = models.ManyToManyField(Course, related_name='students')