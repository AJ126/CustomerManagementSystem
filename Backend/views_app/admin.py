from django.contrib import admin
from views_app.models import *
# Register your models here.
@admin.register(company)
class companyAdmin(admin.ModelAdmin):
    list_display = ('name', 'info')
   # list_editable = ('name',)