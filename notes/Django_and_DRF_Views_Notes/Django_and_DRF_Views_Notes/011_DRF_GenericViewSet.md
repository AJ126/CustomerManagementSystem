# 011. DRF `GenericViewSet`

## 1. What is it?

`GenericViewSet` combines the action-based behavior of ViewSets with the reusable facilities of `GenericAPIView`.

It gives you tools such as `queryset`, `serializer_class`, `get_queryset()`, `get_serializer()`, and `get_object()`, but it does not provide the standard CRUD actions by itself.

## 2. Example

```python
from rest_framework.viewsets import GenericViewSet
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(GenericViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Add action methods or mixins for the operations you need.
```

As written, this class has the generic facilities, but no list/create/retrieve/update/delete action implementations. Add the required mixins or implement actions.

## 3. Why do we use it?

- To get `GenericAPIView` facilities in a ViewSet structure.
- To combine selected mixins with a ViewSet.
- To choose exactly which actions the API supports.

## 4. When should we use it?

Use `GenericViewSet` when you want router-friendly ViewSet organization and generic queryset/serializer helpers, but you do not need every standard CRUD action.

## 5. Important relationship

- `GenericViewSet` inherits from `ViewSetMixin` and `GenericAPIView`.
- `ModelViewSet` builds on `GenericViewSet` and adds the standard CRUD mixins.
- `ReadOnlyModelViewSet` adds only list and retrieve behavior.

## 6. Memory tip

**GenericViewSet = ViewSet structure + GenericAPIView facilities; actions still need to be supplied.**
