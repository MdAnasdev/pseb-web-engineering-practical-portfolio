# Django Marketplace Lecture Notes (26 Dec 2026)

Notes from the PSEB Web Engineering online class on building a Django
marketplace project (Rohi Mart).

## Covered
- Marketplace structure: shops, products, and how they relate in models
- Django admin: registering models so products and shops can be managed
- Forms and POST requests for creating a shop

## Open points to fix/practise
- Admin product-image preview not showing yet
- create_shop view: CSRF token and POST handling need checking
- Next: product and shop APIs (returning JSON)
- Deferred for later: cart and checkout

## Key reminders
- Every form that changes data needs {% csrf_token %}
- Use POST for create/update actions, GET only for reading
- Check the view, URL, and template together when a form does not submit
