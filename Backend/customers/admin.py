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

@admin.register(Author)
class authorAdmin(admin.ModelAdmin):
    list_display = ['name', 'info', 'email']

@admin.register(Book)
class bookAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'author']

@admin.register(Profile)
class profileAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'address']

@admin.register(Course)
class courseAdmin (admin.ModelAdmin):
    list_display = ['name']

@admin.register(Student)
class studentAdmin (admin.ModelAdmin):
    list_display = ['name']