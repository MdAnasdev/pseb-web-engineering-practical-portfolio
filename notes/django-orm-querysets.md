# Django ORM QuerySets: Filtering and Ordering

Notes from my PSEB Web Engineering practice (30 Dec 2026).

## What a QuerySet is
- A QuerySet is a lazy collection of database rows returned by a model manager,
  for example `Employee.objects.all()`.
- Lazy means the SQL query does not run until the results are actually used
  (iterated, counted with `len()`, or converted to a list).

## Common filters
- `Employee.objects.filter(department="IT")` returns only matching rows.
- `Employee.objects.exclude(is_active=False)` returns rows that do not match.
- Field lookups use double underscores:
  - `salary__gte=50000` means salary greater than or equal to 50000.
  - `name__icontains="ali"` means case-insensitive contains.
  - `joined__year=2026` filters by the year part of a date field.

## Ordering and slicing
- `Employee.objects.order_by("-salary")` sorts highest salary first;
  the minus sign means descending order.
- `Employee.objects.order_by("name")[:5]` returns only the first 5 rows,
  which Django translates into a SQL LIMIT.

## Getting one object
- `Employee.objects.get(id=1)` returns exactly one row and raises
  `Employee.DoesNotExist` if there is no match, so wrap it in try/except
  or use `get_object_or_404` in views.
- `Employee.objects.filter(department="IT").count()` counts matching rows
  in the database instead of loading them into Python.
