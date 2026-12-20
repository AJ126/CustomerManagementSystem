from rest_framework.exceptions import APIException
from rest_framework import status


class InsufficientStock(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Not enough stock available."
    default_code = "insufficient_stock"

class ProductUnavailable(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "This product is currently unavailable."
    default_code = "product_unavailable"


class DuplicateCustomer(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "A customer with this information already exists."
    default_code = "duplicate_customer"

# raise error any where in application
# raise InsufficientStock()
# raise ProductUnavailable()
# raise DuplicateCustomer()