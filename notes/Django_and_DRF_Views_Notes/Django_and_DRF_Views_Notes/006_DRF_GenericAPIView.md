# 006. DRF `GenericAPIView`

## 1. What is it?

`GenericAPIView` extends DRF's `APIView` and adds reusable facilities for working with querysets and serializers.

It gives you useful tools, but you still write the HTTP method logic yourself unless you combine it with mixins or use a concrete generic view.

## 2. Main attributes

```python
queryset = Product.objects.all()
serializer_class = ProductSerializer
```

- `queryset`: defines the default set of objects the view works with.
- `serializer_class`: tells the view which serializer class to use.

## 3. Example

```python
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer

class ProductListAPIView(GenericAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request):
        products = self.get_queryset()
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)
```

Notice that we still wrote `get()`. `GenericAPIView` supplies helpers; it does not automatically decide that GET should list records.

## 4. Important helper methods

| Method | Purpose |
|---|---|
| `get_queryset()` | Gets the queryset used by the view |
| `get_serializer()` | Creates a serializer instance |
| `get_serializer_class()` | Gets the serializer class |
| `get_object()` | Gets the single object for the view's lookup |
| `get_serializer_context()` | Builds context passed to the serializer |

Other generic facilities include pagination and integration with filtering.

## 5. Why do we use it?

- To avoid repeatedly writing queryset and serializer setup.
- To use helper methods such as `get_queryset()`, `get_serializer()`, and `get_object()`.
- To combine reusable API facilities with custom request logic.
- To use it as the foundation for mixins and concrete generic views.

## 6. When should we use it?

Use `GenericAPIView` when you want the control of `APIView` but also want reusable queryset, serializer, lookup, pagination, or filtering facilities.

## 7. Important points

- `GenericAPIView` inherits from `APIView`.
- It does not automatically implement `get()`, `post()`, `put()`, or `delete()`.
- Use `self.get_queryset()` rather than directly repeating the class-level queryset when you want the view's queryset behavior to be respected.
- Use `self.get_serializer()` so configured serializer behavior and context are applied.
- For user-specific data, filter the queryset appropriately and configure permissions; do not expose every user's records.

## 8. Memory tip

**GenericAPIView = APIView + reusable API facilities; you still decide the operations.**
