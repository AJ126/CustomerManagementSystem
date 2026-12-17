from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination, CursorPagination, BasePagination
from rest_framework.response import Response
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from rest_framework.exceptions import NotFound
from rest_framework.utils.urls import replace_query_param

class CustomerPagination(PageNumberPagination):
	# page_size = 10
    page_size = 5
    '''
        we can also remove below properties and methods
        these properties we can add for custom response like
        page_size_query_param = if we want more records on page like ?page_size=20
        its return 20 records
        max_page_size:  max limit of per page
        get_paginated_response() this method is used to create custom respose
    '''
    page_size_query_param = 'page_size'
    max_page_size = 50

    def get_paginated_response(self, data):
        return Response({
            'total_records': self.page.paginator.count,
            'next_page': self.get_next_link(),
            'previous_page': self.get_previous_link(),
            'customers': data
        })

# create a custom limit offset pagination
class customLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 10 # Default records returned
    limit_query_param = 'limit' # Query parameter for the limit
    offset_query_param = 'offset' # Query parameter for the offset
    max_limit = 50 # Maximum records allowed per request

# cursor pagination
class customCursorPagination(CursorPagination):
    page_size = 10
    # ordering =' -created_at' # show records as decending  order by created_at
    ordering = 'name'


#
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

# custom pagination usiing base pagination class
class SimpleCustomPagination(BasePagination):
    page_size = 10
    page_query_param = 'page'
    def paginate_queryset(self, queryset, request, view=None):
        paginator = Paginator(queryset, self.page_size)
        page_number = request.query_params.get(self.page_query_param, 1)
        try:
            self.page = paginator.page(page_number)
        except (EmptyPage, PageNotAnInteger):
            raise NotFound('Invalid page.')
        self.request = request
        return list(self.page.object_list)
    
    def get_paginated_response(self, data):
        return Response({
            'count': self.page.paginator.count,
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'results': data
        })

    def get_next_link(self):
        if not self.page.has_next():
            return None
        url = self.request.build_absolute_uri()
        return replace_query_param(
            url,
            self.page_query_param,
            self.page.next_page_number()
        )

    def get_previous_link(self):
        if not self.page.has_previous():
            return None
        url = self.request.build_absolute_uri()
        return replace_query_param(
            url,
            self.page_query_param,
            self.page.previous_page_number()
        )

