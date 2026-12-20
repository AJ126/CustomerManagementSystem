# custom exception handler
from rest_framework.views import exception_handler
from rest_framework.exceptions import ErrorDetail


# def custom_exception_handler(exc, context):
#     response = exception_handler(exc, context)
#     if response is not None:
#         custom_response = {
#             "success": False,
#             "message": "Request failed.",
#             "errors": response.data
#         }
#         response.data = custom_response
#     return response

def get_error_codes(data):
    if isinstance(data, dict):
        return {key: get_error_codes(value) for key, value in data.items()}
    if isinstance(data, list):
        return [get_error_codes(item) for item in data]
    if isinstance(data, ErrorDetail):
        return data.code
    return None

# Create the standardized response
def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return None
    error_codes = get_error_codes(response.data)
    response.data = {
        "success": False,
        "status_code": response.status_code,
        "message": "Request failed.",
        "errors": response.data,
        "error_code": error_codes
    }
    return response