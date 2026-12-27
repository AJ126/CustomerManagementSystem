from django.http import JsonResponse
import time
import uuid

class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print("Request is coming")
        response = self.get_response(request)
        print("Response is going")
        return response


# Calculate API Execution Time
class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.perf_counter()
        response = self.get_response(request)
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        print(f"Path: {request.path} | " f"Time: {execution_time:.4f} seconds")
        return response

# Add a Custom Response Header
class CustomHeaderMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["X-App-Name"] = "CustomerManagement"
        return response

# Generate a Unique Request ID
class RequestIDMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request_id = uuid.uuid4().hex
        request.request_id = request_id
        response = self.get_response(request)
        response["X-Request-ID"] = request_id
        return response

# stop request
# url: http://localhost:8000/api/maintenance-test/
class MaintenanceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/api/maintenance-test/"):
            return JsonResponse(
                {"message": "Application is under maintenance."},
                status=503
            )
        response = self.get_response(request)
        return response