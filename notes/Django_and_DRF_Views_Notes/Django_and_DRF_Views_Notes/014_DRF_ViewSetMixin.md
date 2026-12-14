# 014. DRF `ViewSetMixin`

## 1. What is it?

`ViewSetMixin` is a foundational mixin used by DRF's ViewSet classes. It provides the machinery that connects incoming HTTP methods to ViewSet action methods.

For example, it can map GET to `list()` for a collection route and GET to `retrieve()` for a detail route.

## 2. Why do we use it?

It enables ViewSet-style action mapping and supports the router-based way of connecting URLs to actions.

## 3. Where does it fit?

A simplified relationship is:

```text
ViewSetMixin + APIView
        |
      ViewSet

ViewSetMixin + GenericAPIView
        |
  GenericViewSet
        |
   +----+----------------------+
   |                           |
ModelViewSet          ReadOnlyModelViewSet
```

`ModelViewSet` and `ReadOnlyModelViewSet` add their respective action implementations through mixins.

## 4. Do we normally use it directly?

Usually, no. In normal application code, you inherit from `ViewSet`, `GenericViewSet`, `ModelViewSet`, or `ReadOnlyModelViewSet`.

You generally do not need to build a ViewSet directly from `ViewSetMixin`.

## 5. Important point

`ViewSetMixin` is not a ready-made CRUD class. It provides ViewSet action-mapping behavior; the actual actions come from the ViewSet class and any mixins it uses.

## 6. Memory tip

**ViewSetMixin = the foundation that connects HTTP requests to ViewSet actions.**
