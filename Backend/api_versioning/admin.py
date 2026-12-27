from django.contrib import admin
from api_versioning.models  import *

# Register your models here.
@admin.register(TestProduct)
class TestProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price']
    list_editable = ['name', 'price']
    search_fields = ['name']