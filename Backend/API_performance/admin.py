from django.contrib import admin
from API_performance.models import *

# Register your models here.
@admin.register(NewCustomer)
class NewCustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'email', 'age']
    list_editable = ['name', 'email', 'age']
    search_fields = ['name', 'email']
    list_filter = ['name', 'email']