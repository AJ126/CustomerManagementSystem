# 008. DRF Concrete Generic Views (DRF Generic Views)

## 1. What are they?

Concrete generic views are ready-made DRF API view classes that combine `GenericAPIView` with the mixins needed for a common operation.

Instead of combining `GenericAPIView` and mixins yourself, you inherit from a ready-made class.

## 2. Common classes

| Class | Built-in operation | Usual HTTP method |
|---|---|---|
| `ListAPIView` | List records | GET |
| `CreateAPIView` | Create a record | POST |
| `RetrieveAPIView` | Retrieve one record | GET |
| `UpdateAPIView` | Update one record | PUT, PATCH |
| `DestroyAPIView` | Delete one record | DELETE |
| `ListCreateAPIView` | List and create | GET, POST |
| `RetrieveUpdateAPIView` | Retrieve and update | GET, PUT, PATCH |
| `RetrieveDestroyAPIView` | Retrieve and delete | GET, DELETE |
| `RetrieveUpdateDestroyAPIView` | Retrieve, update, and delete | GET, PUT, PATCH, DELETE |

## 3. Example

```python
from rest_framework.generics import ListCreateAPIView
from .models import Product
from .serializers import ProductSerializer

class ProductListCreateAPIView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
```

The class already connects GET to listing and POST to creating. You do not need to write those basic handlers.

## 4. Why do we use them?

- To implement standard CRUD endpoints with less code.
- To avoid manually combining `GenericAPIView` and mixins.
- To keep common API views short and readable.

## 5. When should we use them?

Use a concrete generic view when the endpoint matches one of the standard operations in the table.

If you need custom behavior, you can override methods such as:

- `get_queryset()` — customize which records are returned.
- `get_serializer_class()` — choose a serializer dynamically.
- `perform_create()` — customize what happens when creating.
- `perform_update()` — customize what happens when updating.
- `perform_destroy()` — customize what happens when deleting.

## 6. Important points

- These classes still use `queryset` and `serializer_class`.
- They provide standard method-to-operation wiring.
- You can override their behavior when required.
- Apply appropriate permissions and user-specific queryset filtering.

## 7. Memory tip

**Concrete Generic Views = GenericAPIView + selected mixins already combined.**
