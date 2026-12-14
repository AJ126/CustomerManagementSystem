# 010. DRF `ViewSet`

## 1. What is it?

`ViewSet` is the basic action-based ViewSet class. It groups related API actions in one class, but you write the action logic yourself.

Unlike `APIView`, its usual handler names are `list()`, `retrieve()`, and `create()` rather than `get()` and `post()`.

## 2. Example

```python
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response

class ProductViewSet(ViewSet):
    def list(self, request):
        return Response({"message": "All products"})

    def retrieve(self, request, pk=None):
        return Response({"message": f"Product {pk}"})

    def create(self, request):
        return Response({"message": "Create product"})
```

## 3. Why do we use it?

- To group related actions in one class.
- To organize endpoints around a resource.
- To use router-based URL mapping.

## 4. When should we use it?

Use `ViewSet` when you want the action-based structure but need to implement the action logic yourself.

## 5. Important points

- `ViewSet` does not automatically provide model CRUD behavior.
- You implement the actions you want to support.
- A router maps HTTP requests and URLs to actions.
- `GenericViewSet` adds generic queryset and serializer facilities.

## 6. Memory tip

**ViewSet = one class for related actions, but you write the actions yourself.**
