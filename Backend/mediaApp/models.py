from django.db import models

# Create your models here.
class Document(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='documents/')

class CustomerProfilePicture(models.Model):
    name = models.CharField(max_length=100)
    profile_image = models.ImageField(upload_to='profiles/')