# SQL Window Functions Notes

Window functions calculate a value across a set of rows related to the
current row, without collapsing those rows into one like `GROUP BY` does.
The `OVER` clause defines the window.

## ROW_NUMBER()

Gives each row a unique sequential number within its partition.
Useful for picking the latest row per group.

```sql
SELECT
    student_id,
    course,
    marks,
    ROW_NUMBER() OVER (
        PARTITION BY course
        ORDER BY marks DESC
    ) AS position_in_course
FROM results;
```

## RANK() and DENSE_RANK()

Both rank rows by the `ORDER BY` inside `OVER`. They differ when there
are ties:

- `RANK()` skips numbers after a tie: 1, 2, 2, 4.
- `DENSE_RANK()` does not skip: 1, 2, 2, 3.

```sql
SELECT
    name,
    marks,
    RANK() OVER (ORDER BY marks DESC) AS rank_with_gaps,
    DENSE_RANK() OVER (ORDER BY marks DESC) AS dense_rank
FROM students;
```

## Running total with SUM() OVER

An aggregate with `OVER` keeps every row and can build a running total.

```sql
SELECT
    order_date,
    amount,
    SUM(amount) OVER (ORDER BY order_date) AS running_total
FROM orders;
```

## Key points

- `PARTITION BY` restarts the calculation for each group.
- `ORDER BY` inside `OVER` controls the order within the window.
- Window functions run after `WHERE` and `GROUP BY`, so filter on them
  in an outer query or a CTE, not in `WHERE`.
