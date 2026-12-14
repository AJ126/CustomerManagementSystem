# Django REST Framework (DRF) Views — Quick Selection Guide

This file is the quick guide. Open the linked note for the full explanation and code examples.

## Sequence

| Order | View | When to use it |
|---|---|---|
| 004 | [DRF Function-Based Views](004_DRF_Function_Based_Views.md) | Use them when the API is small and a normal Python function with `@api_view` is the clearest option. |
| 005 | [APIView](005_DRF_APIView.md) | Use it when you need custom API logic and want to write the HTTP method handlers yourself. |
| 006 | [GenericAPIView](006_DRF_GenericAPIView.md) | Use it when you still want to write your own HTTP method logic but need reusable queryset, serializer, object-lookup, and other generic facilities. |
| 007 | [Mixins](007_DRF_Mixins.md) | Use them when you want selected ready-made CRUD operations and want to decide how to connect them to HTTP methods. |
| 008 | [Concrete Generic Views](008_DRF_Concrete_Generic_Views.md) | Use them when your endpoint matches standard operations such as list, create, retrieve, update, or delete and you want DRF to wire them together. |
| 009 | [ViewSets overview](009_DRF_ViewSets_Overview.md) | Use ViewSets when you want related resource actions grouped into one class, commonly with router-generated URLs. |
| 010 | [ViewSet](010_DRF_ViewSet.md) | Use it when you want action-based organization but want to implement the actions yourself. |
| 011 | [GenericViewSet](011_DRF_GenericViewSet.md) | Use it when you want ViewSet organization plus GenericAPIView facilities, and will add the actions you need. |
| 012 | [ModelViewSet](012_DRF_ModelViewSet.md) | Use it when you need the standard full CRUD actions for a model and want to connect them with a router. |
| 013 | [ReadOnlyModelViewSet](013_DRF_ReadOnlyModelViewSet.md) | Use it when users should only list and view records, not create, update, or delete them through the API. |
| 014 | [ViewSetMixin](014_DRF_ViewSetMixin.md) | Usually you do not use it directly; it is the foundation that maps HTTP requests to ViewSet actions. |

## Simple memory formula

- **APIView** = custom API handling.
- **GenericAPIView** = APIView + reusable API facilities.
- **Mixins** = individual ready-made operations.
- **Concrete Generic Views** = GenericAPIView + selected mixins already combined.
- **ViewSets** = related API actions grouped together.
- **ModelViewSet** = standard full CRUD actions.
- **ReadOnlyModelViewSet** = list and retrieve only.

## Which one should I choose?

- Need full custom request logic? Start with **APIView**.
- Need queryset/serializer helpers but custom method logic? Use **GenericAPIView**.
- Need only a few ready-made operations with custom wiring? Combine **GenericAPIView + mixins**.
- Need a standard endpoint with little code? Use a **Concrete Generic View**.
- Need related actions grouped and router URLs? Use a **ViewSet** family class.
- Need standard full model CRUD? Use **ModelViewSet**.
- Need read-only list/detail API? Use **ReadOnlyModelViewSet**.

> Note: This is a learning sequence from basic building blocks to higher-level abstractions, not a rule that every project must use every view type in order.
