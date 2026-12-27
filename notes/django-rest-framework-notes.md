# Django REST Framework Lecture Notes (27 Dec 2026)

Notes from the PSEB Web Engineering online class on Django REST
Framework (DRF) architecture and API data flow.

## How a DRF request flows
1. Client sends an HTTP request (GET, POST, PUT, DELETE) to an API URL.
2. The URL routes the request to a view.
3. The view uses a serializer to convert between model objects and
   JSON data.
4. The response goes back as JSON with an HTTP status code.

## Serializers
- Serialization: model instance -> Python dict -> JSON (for responses).
- Deserialization: incoming JSON -> validated data -> model instance.
- A ModelSerializer builds fields from the model automatically.
- Always call serializer.is_valid() before serializer.save().

## Status codes to remember
- 201 Created: a new record was created successfully (POST).
- 200 OK: request succeeded (GET, PUT, PATCH).
- 400 Bad Request: validation failed; return serializer.errors.
- 404 Not Found: the requested record does not exist.

## Mini-assignment practised in class
- Student Management API: list students, add a student, and return
  clear validation errors when required fields are missing.

## Key reminders
- Return serializer.data on success and serializer.errors on failure.
- Use the right status code; do not return 200 for a created record.
- Keep views thin: validation belongs in the serializer.
