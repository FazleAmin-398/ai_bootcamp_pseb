# Assignment A2: Contact book

**Covers:** Saturday morning (lists, dicts, string methods, exceptions, JSON files)
**Optional practice** (not graded) · **Work:** individual

## Your task

Build a command-line contact book that saves to `contacts.json`.

**Part 1 (autograded):** in `contacts.py`, write the 11 functions: validation (`is_valid_phone`,
`is_valid_email`, `clean_phone`), the operations (`add_contact`, `search_contacts`,
`update_contact`, `delete_contact`, `sorted_by_name`) and storage (`save_contacts`,
`load_contacts`). Docstrings explain the exact rules.

**Part 2 (graded by hand):** write `main()`, a menu with six options: list, add, search,
update, delete, quit. It must:

- load contacts when it starts and save after every change,
- never crash on bad input (a wrong phone number, a letter instead of a menu number),
- print clear messages ("Saved.", "Error: Invalid email: ...").

Run it with `uv run python contacts.py`.

## Grading (100 points)

| Part | Points |
| --- | --- |
| Autograder tests | 60 |
| `main()` menu works and never crashes (instructor tries 10 bad inputs) | 20 |
| Code quality: small functions, clear names, `ruff check` clean | 10 |
| At least 8 meaningful commits | 10 |

## Rules

- Do not edit `tests/`. Do not commit `contacts.json`: it holds personal data and is listed in `.gitignore`.
- AI tools may explain; the code must be yours.
