# Assignment A6: SQL

**Covers:** Sunday, SQL 1 and 2 (SELECT, WHERE, GROUP BY, HAVING, JOINs, subqueries, schema design)
**Due:** 14 days after the weekend · **Work:** individual

## Part A (autograded, 70 points): 15 queries on `campus.db`

Each file in `queries/` holds one question as a comment. Write **one** query under it.

```bash
uv sync
uv run pytest -v                         # check all 15
uv run pytest -v -k q07                  # check just one
```

Explore the data with DB Browser for SQLite (open `campus.db`) while you work. The schema:

```
departments (dept_code PK, name, building)
instructors (instructor_id PK, name, dept_code FK, hire_year)
courses     (course_id PK, code, title, dept_code FK, credits, instructor_id FK, may be NULL)
students    (student_id PK, name, email, city, enrollment_year, dept_code FK)
enrollments (student_id FK, course_id FK, semester, score)   -- score NULL = in progress
```

The checker compares values and order, not column names. If a test says "right shape, but
the values or the ORDER are different", check your `ORDER BY`, your rounding, and your filters.

## Part B (graded by hand, 20 points): design your own database

Pick a small domain you know: a cricket league, a clinic's appointments, a shop's orders,
a hostel's rooms.

1. In `part_b/schema.sql`, write `CREATE TABLE` statements for **at least 3 related tables**
   with primary keys, foreign keys, and sensible `NOT NULL` / `UNIQUE` rules.
2. Add `INSERT` statements with at least 8 rows in the main table.
3. In `part_b/queries.sql`, write **10 queries** that answer real questions about your data.
   Include at least: 2 JOINs, 1 LEFT JOIN, 2 GROUP BY (one with HAVING), and 1 subquery.
   Put the question as a comment above each query.

Test it: `uv run python -c "import sqlite3; c=sqlite3.connect('part_b/mine.db'); c.executescript(open('part_b/schema.sql').read())"`
(Do not commit `mine.db`.)

## Commits (10 points)

At least 8 meaningful commits.
