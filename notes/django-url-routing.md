# Django URL Routing Notes

## How routing works
- Django checks each pattern in `urlpatterns` from top to bottom.
- The first pattern that matches the requested path is used.
- The matched pattern calls its view function, passing the request and any captured values.
- If no pattern matches, Django returns a 404 response.

## Path converters
Converters capture part of the URL and convert it to a Python type:

- `str` - any non-empty text without a slash (the default)
- `int` - a non-negative integer, passed to the view as an `int`
- `slug` - letters, numbers, hyphens and underscores
- `uuid` - a UUID value

## Example

```python
# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("products/<int:product_id>/", views.product_detail, name="product-detail"),
    path("category/<slug:category_slug>/", views.category, name="category"),
]
```

```python
# views.py
from django.http import HttpResponse

def product_detail(request, product_id):
    return HttpResponse(f"Product {product_id}")
```

## Named URLs
- Giving a route a `name` lets templates and views build its URL with `reverse()` or the `url` template tag.
- This avoids hard-coding paths, so URLs can change in one place.

## Key points to remember
- Order matters: put more specific patterns before general ones.
- A trailing slash in a pattern means the URL should end with a slash.
- Use `include()` to split routes across apps and keep each app's URLs tidy.
