# 009. DRF ViewSets — Overview

## 1. What are ViewSets?

A ViewSet groups related API actions in one class. Instead of creating separate view classes for each related endpoint, you organize actions such as listing, retrieving, creating, updating, and deleting together.

ViewSets are commonly connected to URLs using DRF routers.

## 2. ViewSet action names

| Action | Meaning | Common HTTP method |
|---|---|---|
| `list()` | Get all records | GET |
| `retrieve()` | Get one record | GET |
| `create()` | Create a record | POST |
| `update()` | Fully update a record | PUT |
| `partial_update()` | Partially update a record | PATCH |
| `destroy()` | Delete a record | DELETE |

ViewSets use action methods rather than defining `get()` and `post()` methods directly.

## 3. Main ViewSet family

| Class | What it provides |
|---|---|
| `ViewSet` | Action-based structure; you implement the actions |
| `GenericViewSet` | ViewSet actions structure plus `GenericAPIView` facilities |
| `ModelViewSet` | Standard model CRUD actions |
| `ReadOnlyModelViewSet` | Read-only list and detail actions |

Each class has its own note:
- [ViewSet](010_DRF_ViewSet.md)
- [GenericViewSet](011_DRF_GenericViewSet.md)
- [ModelViewSet](012_DRF_ModelViewSet.md)
- [ReadOnlyModelViewSet](013_DRF_ReadOnlyModelViewSet.md)
- [ViewSetMixin](014_DRF_ViewSetMixin.md)

## 4. Why do we use ViewSets?

- To keep related API operations together.
- To reduce repeated view and URL configuration.
- To use routers to generate standard URL patterns.

## 5. When should we use them?

Use ViewSets when your API represents a resource with related actions and you want to organize those actions together, often with a router.

## 6. Important router example

```python
# views.py
from rest_framework.viewsets import ModelViewSet
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
```

```python
# urls.py
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

router = DefaultRouter()
router.register("products", ProductViewSet, basename="product")

urlpatterns = router.urls
```

A router maps URL patterns to ViewSet actions. A ViewSet is not connected with `.as_view()` in the same simple way as an APIView; routers are the common approach.

## 7. Memory tip

**ViewSets = related API actions grouped together, commonly connected using routers.**
