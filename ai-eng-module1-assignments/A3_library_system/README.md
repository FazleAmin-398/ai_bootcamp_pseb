# Assignment A3: Library management system

**Covers:** Saturday afternoon (classes, inheritance, abstract classes, composition, dataclasses)
**Due:** 7 days after the weekend · **Work:** individual

## Your task

`library_system.py` sketches a library that lends books, e-books and DVDs. Write every
method marked `TODO`.

```
LibraryItem (abstract)   ── Book ── EBook
                         └─ DVD
Library  HAS  items, members, loans
Loan (dataclass) links one item to one member
```

| Item | Loan period | Fine per day late |
| --- | --- | --- |
| Book | 14 days | Rs 20 |
| EBook | 21 days | Rs 0 (expires automatically) |
| DVD | 7 days | Rs 50 |

Members can have at most `max_loans` items at a time (default 3).

Dates use Python's `datetime.date`, for example `date(2026, 1, 15)`, and
`timedelta(days=14)` to add days. Every method that depends on "today" takes it as a
parameter. This makes the code easy to test (no hidden clock).

```bash
uv run pytest -v
```

## Part 2 (graded by hand): a short design note

Add a file `DESIGN.md` (half a page) answering:

1. Why is `EBook` a subclass of `Book`, but `Library` is **not** a subclass of anything?
2. Why do methods take `today` as a parameter instead of calling `date.today()` inside?
3. One feature you would add next (for example reservations), and which class it belongs in.

## Grading (100 points)

| Part | Points |
| --- | --- |
| Autograder tests | 70 |
| `DESIGN.md` answers | 15 |
| Code quality and commits (at least 8) | 15 |
