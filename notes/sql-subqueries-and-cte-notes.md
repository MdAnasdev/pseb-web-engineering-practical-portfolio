# SQL Subqueries and CTEs

## Subquery
A subquery is a query inside another query. It is useful when a filter
depends on a calculated value, for example products priced above the
average price:

```sql
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products);
```

The inner query runs first and returns one value (the average), then the
outer query compares each row against it.

## Common Table Expression (CTE)
A CTE names a temporary result set with `WITH`, so a long query stays
readable and the named result can be reused in the main query:

```sql
WITH region_totals AS (
    SELECT region, SUM(sales) AS total_sales
    FROM orders
    GROUP BY region
)
SELECT region, total_sales
FROM region_totals
WHERE total_sales > 1000
ORDER BY total_sales DESC;
```

## Subquery vs CTE
- Use a subquery for a small, one-off condition inside `WHERE` or `SELECT`.
- Use a CTE when the intermediate result is complex, reused, or easier to
  read when named step by step.
- A CTE only exists for that single statement; it does not create a table.

## Practice check
1. Find employees whose salary is above the company average (subquery).
2. First total sales per region with a CTE, then keep only the top region.
