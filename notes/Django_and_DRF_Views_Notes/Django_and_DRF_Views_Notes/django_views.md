# Django Views — Quick Selection Guide

This file is the quick guide. Open the linked note for the full explanation and code examples.

## Sequence

| Order | View | When to use it |
|---|---|---|
| 001 | [Django Function-Based View (FBV)](001_Django_Function_Based_View.md) | Use it when your page has simple logic and you prefer handling the request in one normal Python function. |
| 002 | [Django Class-Based View (`View`)](002_Django_Class_Based_View.md) | Use it when you want a class structure and separate methods such as `get()` and `post()`, but want to write the logic yourself. |
| 003 | [Django Generic Class-Based Views](003_Django_Generic_Class_Based_Views.md) | Use them when building normal Django HTML pages and want ready-made operations such as listing, displaying, creating, updating, or deleting records. |

## Simple memory formula

- **FBV** = one function handles the request.
- **Django `View`** = class structure; you write the HTTP method logic.
- **Django Generic Views** = ready-made HTML page and form operations.

> Important: Django Generic Views and DRF Generic Views are different families. Django Generic Views are mainly for server-rendered pages; DRF Generic Views are for APIs.
