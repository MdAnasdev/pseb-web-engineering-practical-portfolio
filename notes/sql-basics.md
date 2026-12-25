# SQL Basics

_26 Dec 2026 — PSEB web engineering practice_

## Core commands

- `SELECT` reads data from a table.
- `WHERE` filters rows that match a condition.
- `ORDER BY` sorts the results.
- `INSERT INTO` adds new rows.
- `UPDATE` changes existing rows and should normally include a `WHERE` clause.
- `DELETE` removes rows and should also be used carefully with `WHERE`.

## Example

```sql
SELECT id, name, email
FROM students
WHERE course = 'Web Engineering'
ORDER BY name;
```

## Key idea

A primary key uniquely identifies each row, while a foreign key links a row to a record in another table.
