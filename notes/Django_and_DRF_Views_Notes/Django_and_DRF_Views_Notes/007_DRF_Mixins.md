# 007. DRF Mixins

## 1. What are they?

DRF mixins are reusable classes that provide ready-made methods for common database operations.

A mixin supplies an operation, but it is not normally a complete API view by itself. Mixins are commonly combined with `GenericAPIView`.

## 2. Five important model mixins

| Mixin | Method it provides | Purpose |
|---|---|---|
| `ListModelMixin` | `list()` | Get a list of records |
| `CreateModelMixin` | `create()` | Create a record |
| `RetrieveModelMixin` | `retrieve()` | Get one record |
| `UpdateModelMixin` | `update()` and `partial_update()` | Update a record |
| `DestroyModelMixin` | `destroy()` | Delete a record |

## 3. Example: list and create

```python
from rest_framework.generics import GenericAPIView
from rest_framework.mixins import ListModelMixin, CreateModelMixin
from .models import Product
from .serializers import ProductSerializer

class ProductListCreateAPIView(
    GenericAPIView,
    ListModelMixin,
    CreateModelMixin,
):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
```

## 4. How does this work?

- `GenericAPIView` provides queryset and serializer facilities.
- `ListModelMixin` provides the `list()` operation.
- `CreateModelMixin` provides the `create()` operation.
- You connect HTTP methods to the mixin methods in your class.

## 5. Why do we use them?

- To avoid writing common CRUD logic repeatedly.
- To choose only the operations the endpoint needs.
- To retain control over how the operations are connected to HTTP methods.

## 6. When should we use them?

Use mixins with `GenericAPIView` when you want selected ready-made CRUD operations but still want to design the view yourself.

## 7. Important points

- Mixins are reusable building blocks, not usually standalone endpoints.
- The mixin methods are `list`, `create`, `retrieve`, `update`, `partial_update`, and `destroy`.
- You decide which HTTP method calls which mixin method.
- Concrete generic views already combine the common mixins with `GenericAPIView` for you.

## 8. Memory tip

**Mixins = individual ready-made operations that you combine as needed.**
