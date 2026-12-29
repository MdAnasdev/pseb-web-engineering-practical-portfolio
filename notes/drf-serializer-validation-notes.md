# Django REST Framework Serializer Validation Notes

Serializers do more than convert model instances to JSON. When data comes
in from a request, a serializer also checks that the data is valid before
anything is saved to the database.

## The basic flow

1. Pass the incoming data to the serializer.
2. Call `is_valid()` to run the field checks and any custom validation.
3. If it returns `True`, read the cleaned values from `validated_data`.
4. If it returns `False`, read the problems from `serializer.errors` and
   return them in the response instead of saving.

```python
serializer = ProductSerializer(data=request.data)
if serializer.is_valid():
    serializer.save()
    return Response(serializer.data, status=201)
return Response(serializer.errors, status=400)
```

## Field-level validation

To check one field, add a method named `validate_<field_name>`. It receives
the value, returns the value if it is acceptable, and raises
`serializers.ValidationError` if it is not.

```python
def validate_price(self, value):
    if value <= 0:
        raise serializers.ValidationError("Price must be greater than zero.")
    return value
```

## Object-level validation

When a rule involves more than one field, use the `validate` method. It
receives all the cleaned values as a dictionary called `attrs`.

```python
def validate(self, attrs):
    if attrs["start_date"] > attrs["end_date"]:
        raise serializers.ValidationError("Start date cannot be after end date.")
    return attrs
```

## Things to remember

- `is_valid(raise_exception=True)` raises automatically, which keeps view
  code shorter when the default error response is acceptable.
- Never save `request.data` directly; always save through the serializer so
  validation has run first.
- Validation errors are returned per field, which makes it easy for a
  frontend to show the message next to the correct input.
- Built-in field options such as `max_length`, `min_value` and `required`
  handle common checks, so custom methods are only needed for business
  rules.
