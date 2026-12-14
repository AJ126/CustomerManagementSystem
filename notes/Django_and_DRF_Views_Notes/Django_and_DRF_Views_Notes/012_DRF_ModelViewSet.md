# 012. DRF `ModelViewSet`

## 1. What is it?

`ModelViewSet` is a ready-made ViewSet for standard model CRUD operations.

You provide a queryset and serializer class. DRF supplies the standard list, retrieve, create, update, partial-update, and delete actions.

## 2. Example

```python
from rest_framework.viewsets import ModelViewSet
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
```

## 3. Connect it using a router

```python
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")

urlpatterns = router.urls
```

## 4. Standard actions

| Action | Purpose |
|---|---|
| `list()` | Get all products |
| `retrieve()` | Get one product |
| `create()` | Create a product |
| `update()` | Fully update a product |
| `partial_update()` | Partially update a product |
| `destroy()` | Delete a product |

## 5. Why do we use it?

- To create a standard CRUD API with very little code.
- To group all standard model actions in one class.
- To reduce repetitive view and URL configuration.

## 6. When should we use it?

Use `ModelViewSet` when the resource needs the standard list, detail, create, update, and delete operations and you want to use a router.

## 7. Important points

- `ModelViewSet` provides all standard CRUD actions, but you still configure the queryset, serializer, permissions, and any required custom behavior.
- Override methods such as `get_queryset()` or `perform_create()` when your application needs custom behavior.
- Do not expose every user's data accidentally; scope the queryset and configure permissions correctly.
- If the API should only read data, consider `ReadOnlyModelViewSet`.

## 8. Memory tip

**ModelViewSet = queryset + serializer + all standard model CRUD actions.**
