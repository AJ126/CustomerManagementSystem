# 003. Django Generic Class-Based Views

## 1. What are they?

Django Generic Class-Based Views are ready-made class-based views for common website tasks. They help you avoid repeating the same HTML-template, form, and model-handling code.

They are mainly used for traditional Django websites that render HTML pages.

## 2. Common generic views

| View | Main purpose |
|---|---|
| `TemplateView` | Display a template |
| `ListView` | Display a list of objects |
| `DetailView` | Display one object's details |
| `CreateView` | Display a form and create an object |
| `UpdateView` | Display a form and update an object |
| `DeleteView` | Confirm and delete an object |

## 3. Example: `ListView`

```python
# views.py
from django.views.generic import ListView
from .models import Product

class ProductListView(ListView):
    model = Product
    template_name = "products.html"
    context_object_name = "products"
```

```python
# urls.py
from django.urls import path
from .views import ProductListView

urlpatterns = [
    path("products/", ProductListView.as_view(), name="product-list"),
]
```

Django's `ListView` obtains the objects and makes them available to the template. You do not need to write the basic listing logic yourself.

## 4. Why do we use them?

- To reuse common website-page behavior.
- To reduce repeated code for listing, displaying, creating, updating, and deleting model records.
- To work conveniently with Django templates and forms.

## 5. When should we use them?

Use Django generic views when building a server-rendered Django website with HTML templates and forms.

## 6. Important difference

Django generic views and Django REST Framework generic views are different families.

- Django generic views are designed mainly for website pages and templates.
- DRF generic views are designed for API responses and serializers.

## 7. Memory tip

**Django Generic Views = ready-made HTML website operations.**
