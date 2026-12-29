# SQL Aggregation and GROUP BY Notes

Aggregate functions summarise many rows into one value. `GROUP BY` first splits rows into groups, then an aggregate is calculated for each group.

## Common aggregate functions

- `COUNT(*)` counts all rows in a group, including rows with NULL values.
- `COUNT(column)` counts only rows where that column is not NULL.
- `SUM(column)` and `AVG(column)` add and average numeric values; NULLs are ignored.
- `MIN(column)` and `MAX(column)` return the smallest and largest values.

## Example: students per course

```sql
SELECT course, COUNT(*) AS total_students, AVG(marks) AS average_marks
FROM students
GROUP BY course
ORDER BY average_marks DESC;
```

Every column in the `SELECT` list that is not inside an aggregate function should appear in `GROUP BY` (here, `course`).

## WHERE vs HAVING

- `WHERE` filters individual rows **before** grouping, so it cannot use aggregate functions.
- `HAVING` filters whole groups **after** aggregation.

```sql
SELECT course, COUNT(*) AS total_students
FROM students
WHERE marks >= 40
GROUP BY course
HAVING COUNT(*) > 5;
```

This keeps only passing students first, groups them by course, and then shows courses with more than five such students.

## Key points to remember

- Logical order: `FROM` -> `WHERE` -> `GROUP BY` -> `HAVING` -> `SELECT` -> `ORDER BY`.
- Use an alias such as `AS total_students` so result columns are readable.
- `COUNT(DISTINCT column)` counts unique non-NULL values, useful for questions like how many different cities students come from.
