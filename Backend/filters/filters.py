import django_filters
from filters.models import *

class customFilter(django_filters.FilterSet):
    class Meta:
        model = info
        fields = ['name', 'address', 'status']
