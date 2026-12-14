# 004. DRF Function-Based Views (FBV)

## 1. What are they?

DRF Function-Based Views let you create REST API endpoints using normal Python functions.

The `@api_view` decorator adds DRF API behavior to a function.

## 2. Example

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["GET"])
def product_list(request):
    return Response({"message": "All products"})
```

## 3. Example with GET and POST

```python
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer

@api_view(["GET", "POST"])
def product_list(request):
    if request.method == "GET":
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    serializer = ProductSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)
```

## 4. Why do we use it?

- To create APIs with simple function-based logic.
- It can be easier to read for a small endpoint.
- DRF provides API request/response handling through the decorator.

## 5. When should we use it?

Use it when the API is small and a function is the clearest way to organize the logic.

For larger or more reusable class-based API structures, consider `APIView` or the generic view family.

## 6. Important points

- `@api_view([...])` lists the HTTP methods allowed by the endpoint.
- Use DRF's `Response` for API responses.
- `request.data` contains parsed request-body data.
- This is a DRF view, not an ordinary Django FBV.

## 7. Memory tip

**DRF FBV = create an API using a Python function and `@api_view`.**
