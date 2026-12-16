from django.contrib import admin
from filters.models import *

# Register your models here.
@admin.register(info)
class infoAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'address', 'phone', 'status', 'email', 'created_by', 'updated_by']
    list_editable = ['name', 'email', 'status']

@admin.register(newCustomer)
class newCustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'age', 'city', 'status']
    list_editable = ['age']