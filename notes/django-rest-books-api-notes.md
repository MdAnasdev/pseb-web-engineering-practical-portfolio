# Django REST Framework: Books API Notes

Revision notes from the PSEB Web Engineering class on 1 January 2027,
where a small Books API was built with Django REST Framework.

## Setup order that worked

1. Install Django and Django REST Framework with pip.
2. Start the project, then create the app before adding it to
   INSTALLED_APPS in settings.
3. Define the Book model with title, author and published fields.
4. Run makemigrations, then migrate, so the database table exists.

## How the pieces connect

- The model stores the data.
- BookSerializer converts Book objects to JSON and validates
  incoming JSON before saving.
- A ViewSet handles the standard actions: list, create, retrieve,
  update and delete.
- The router registers the ViewSet at api/books/ and creates the
  URLs automatically.

## Status codes seen in class

- GET list or detail: 200 OK
- POST create: 201 Created
- DELETE: 204 No Content
- Wrong book id in the URL: 404 Not Found

## Things to practise next

- Send a POST request with missing fields and read the 400 error.
- Add filtering so books can be searched by author.
- Protect create and delete so only logged-in users can use them.
