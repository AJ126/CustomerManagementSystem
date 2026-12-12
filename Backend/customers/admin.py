from django.contrib import admin
from customers.models import *

# Register your models here.
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'phone', 'address', 'is_active', 'created_at']
    search_fields = ('name', 'email', 'phone')

@admin.register(fields_form_serializer_option_show)
class fieldsFormSerializerOptionShowAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'phone', 'info', 'number', 'dropdown', 'experience', 'experience_level']