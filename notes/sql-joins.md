# SQL JOINs — Learning Notes

A JOIN combines rows from two tables using a related column, usually a
foreign key in one table that points to the primary key of another.

## Example tables

- `students(id, name)` — one row per student
- `enrolments(id, student_id, course)` — `student_id` refers to `students.id`

## INNER JOIN — only matching rows

Returns students who have at least one enrolment. Students with no
enrolment, and enrolments with no matching student, are left out.

```sql
SELECT students.name, enrolments.course
FROM students
INNER JOIN enrolments
  ON enrolments.student_id = students.id;
```

## LEFT JOIN — all rows from the left table

Returns every student. Where a student has no enrolment, the columns
from `enrolments` come back as `NULL`, which makes LEFT JOIN useful for
finding records with no match:

```sql
SELECT students.name, enrolments.course
FROM students
LEFT JOIN enrolments
  ON enrolments.student_id = students.id
WHERE enrolments.id IS NULL;  -- students enrolled in nothing
```

## RIGHT JOIN

The mirror image of LEFT JOIN: every row from the right-hand table is
kept. In practice I can usually swap the table order and use LEFT JOIN
instead, which reads more naturally.

## Things to remember

- Always state the join condition with `ON`; without it every row pairs
  with every other row (a cross join), which is rarely what I want.
- Use table aliases (`FROM students AS s`) to keep queries short when
  column names repeat across tables.
- A student enrolled in three courses appears three times in the
  result — one row per match, not one row per student.
