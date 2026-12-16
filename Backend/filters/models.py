from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class info(models.Model):
    class Choices(models.TextChoices):
        ACTIVE = 'A', 'Active'
        INACTIVE = 'I', 'Inactive'
        PENDING = 'P', 'Pending'
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    status = models.CharField(max_length=1, choices=Choices, default=Choices.PENDING)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='created_infos')
    updated_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='updated_infos')

class newCustomer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    city = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    age = models.IntegerField()