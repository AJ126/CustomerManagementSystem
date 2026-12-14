# 013. DRF `ReadOnlyModelViewSet`

## 1. What is it?

`ReadOnlyModelViewSet` is a ViewSet that provides only read operations: listing records and retrieving one record.

It does not provide create, update, or delete actions.

## 2. Example

```python
from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(ReadOnlyModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
```

You can register it with a router in the same way as other ViewSets.

## 3. Available actions

| Action | Purpose |
|---|---|
| `list()` | Get all products |
| `retrieve()` | Get one product |

## 4. Why do we use it?

- To provide data without exposing create, update, or delete actions.
- To make an API read-only at the ViewSet action level.

## 5. When should we use it?

Use it for read-only resources, such as a public catalogue or reference information that users can view but must not modify through this API.

## 6. Important points

- It does not provide create, update, partial-update, or destroy actions.
- Read-only actions do not automatically mean the data is public; configure permissions and queryset visibility appropriately.
- It inherits from `GenericViewSet` and includes list/retrieve mixin behavior.

## 7. Memory tip

**ReadOnlyModelViewSet = list + retrieve; no create, update, or delete.**
