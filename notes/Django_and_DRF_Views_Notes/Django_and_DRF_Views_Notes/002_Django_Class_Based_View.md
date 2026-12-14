# 002. Django Class-Based View (CBV) — `View`

## 1. What is it?

Django's `View` is the basic class for creating class-based views. You create a class and define methods such as `get()` and `post()` to handle HTTP methods.

Think of it like a shop manager: each method handles a different type of customer request.

## 2. Example

```python
# views.py
from django.http import JsonResponse
from django.views import View

class ProductView(View):
    def get(self, request):
        return JsonResponse({"message": "Get products"})

    def post(self, request):
        return JsonResponse({"message": "Create product"})
```

Connect a class-based view to a URL using `.as_view()`:

```python
# urls.py
from django.urls import path
from .views import ProductView

urlpatterns = [
    path("products/", ProductView.as_view(), name="products"),
]
```

## 3. Why do we use it?

- It organizes request-handling logic inside a class.
- Different HTTP methods can have separate methods.
- Shared behavior can be placed in reusable class methods or parent classes.

## 4. When should we use it?

Use Django's basic `View` when you want a class-based structure but need to write the request-handling logic yourself.

## 5. Important points

- `View` does not automatically provide database CRUD operations.
- You normally write `get()`, `post()`, `put()`, or `delete()` when you need them.
- Use `.as_view()` in `urls.py`.
- Django's `View` is not the same as DRF's `APIView`.

## 6. Memory tip

**Django View = class structure, but you write the handling logic yourself.**
