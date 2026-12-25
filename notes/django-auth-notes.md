# Django Authentication Notes

_26 Dec 2026 — PSEB Week 5_

## Key points

- Django includes a built-in authentication system with a `User` model.
- `authenticate()` checks a username and password against stored credentials.
- `login()` starts a session for an authenticated user, and `logout()` ends it.
- The `@login_required` decorator protects views so only signed-in users can access them.
- Passwords should always be handled through Django's hashing helpers, never stored as plain text.

## Next practice

Build a small login and logout flow, then test access to a protected page before and after signing in.
