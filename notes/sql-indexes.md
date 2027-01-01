# SQL Indexes

An index helps the database find rows faster, similar to an index at the back of a book. Without an index, the database may scan every row in a table to answer a query.

## When an index helps

- Columns used often in `WHERE` filters, for example `email` or `created_at`.
- Columns used in `JOIN` conditions, usually foreign keys.
- Columns used for sorting with `ORDER BY` when the table is large.

## Example

```sql
CREATE INDEX idx_orders_customer_id
ON orders (customer_id);

CREATE INDEX idx_orders_created_at
ON orders (created_at);
```

After this, a query like the following can use the index instead of scanning the whole table:

```sql
SELECT id, total, created_at
FROM orders
WHERE customer_id = 42
ORDER BY created_at DESC;
```

## Trade-offs

- Indexes speed up reads, but every `INSERT`, `UPDATE`, and `DELETE` must also update the indexes, so writes become a little slower.
- Indexes take extra storage space.
- A column with very few distinct values (for example a yes/no flag) usually gains little from an index.
- A composite index on `(customer_id, created_at)` helps queries filtering by `customer_id`, and by both columns together, but not queries filtering by `created_at` alone.

## Rule of thumb

Add indexes for the queries the application actually runs often, then check with `EXPLAIN` whether the database uses them. Do not index every column blindly.
