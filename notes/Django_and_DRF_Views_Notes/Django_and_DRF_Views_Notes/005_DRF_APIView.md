# 005. DRF `APIView`

## 1. What is it?

`APIView` is DRF's basic class-based API view. It extends Django's `View` and adds REST API features such as DRF requests and responses, authentication, permissions, and content negotiation.

You define methods such as `get()`, `post()`, `put()`, `patch()`, and `delete()` yourself.

## 2. Example

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

class ProductAPIView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
```

Connect it to a URL with `.as_view()`:

```python
path("products/", ProductAPIView.as_view()),
```

## 3. Why do we use it?

- To organize API logic inside a class.
- To get DRF's API-specific request and response handling.
- To control the behavior of each HTTP method.
- To implement custom business logic that does not fit standard CRUD behavior.

## 4. When should we use it?

Use `APIView` when you need strong control over the API request flow or have custom logic.

Example: calculate a shopping cart total, apply discounts, and return a custom result.

## 5. Important points

- You write the HTTP method handlers yourself.
- `APIView` does not automatically provide `queryset` and `serializer_class` helper facilities like `GenericAPIView`.
- It does not automatically implement CRUD operations.
- `GenericAPIView` inherits from `APIView`.

## 6. Memory tip

**APIView = custom API handling; you write the HTTP methods yourself.**
