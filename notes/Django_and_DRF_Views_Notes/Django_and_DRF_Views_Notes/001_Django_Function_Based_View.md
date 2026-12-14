# 001. Django Function-Based View (FBV)

## 1. What is it?

A Function-Based View is a normal Python function that receives an HTTP request and returns an HTTP response.

You write the request-handling logic directly inside the function.

## 2. Example

```python
# views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to ShopSphere")
```

Django calls `home()` when its URL is requested. The function returns the response that Django sends to the browser.

## 3. Why do we use it?

- It is simple and easy to understand.
- It is useful when a view has a small amount of logic.
- You can keep the request handling in one straightforward function.

## 4. When should we use it?

Use an FBV when the page or endpoint has simple logic and a function is easier to read than a class.

For example, a simple home page or a small page that displays a message.

## 5. Important points

- The first parameter is normally `request`.
- You can check `request.method` to handle GET, POST, and other methods.
- Return an `HttpResponse`, `JsonResponse`, or another valid Django response.
- FBV does not automatically provide CRUD operations.

## 6. Example with GET and POST

```python
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])
def product_view(request):
    if request.method == "GET":
        return HttpResponse("Show products")

    if request.method == "POST":
        return HttpResponse("Create product")
```

## 7. Memory tip

**FBV = one function handles the request.**
