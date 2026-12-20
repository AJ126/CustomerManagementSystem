from django.contrib import admin
from mediaApp.models import *

# Register your models here.
@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'file']

@admin.register(CustomerProfilePicture)
class CustomerProfilePictureAdmin(admin.ModelAdmin):
    list_display = ['name', 'profile_image']