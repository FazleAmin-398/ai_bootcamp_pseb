# Assignment A1: Python basics problem set

**Covers:** pre-work + Saturday morning (variables, operators, if/elif/else, loops, functions, strings)
**Due:** 7 days after the weekend
**Weight:** part of the 40% assignment grade · **Work:** individual

## Your task

Open `a1.py`. It contains 12 functions with docstrings that describe exactly what each one
must return. Replace every `raise NotImplementedError` with working code.

| # | Function | Skill |
| --- | --- | --- |
| 1 | `bmi` | arithmetic, `round` |
| 2 | `bmi_category` | if / elif / else |
| 3 | `is_leap_year` | boolean logic with `and` / `or` |
| 4 | `celsius_to_fahrenheit` | formulas |
| 5 | `seconds_to_hms` | `//`, `%`, f-string padding |
| 6 | `is_prime` | loops, early return |
| 7 | `count_words` | `str.split` |
| 8 | `reverse_words` | lists, `join` |
| 9 | `format_name` | string methods, edge cases |
| 10 | `zakat_due` | conditions + percentages |
| 11 | `electricity_bill` | tiered calculation |
| 12 | `caesar_cipher` | `ord`, `chr`, `%` wrap-around |

## How to work

```bash
uv sync                 # first time only
uv run pytest -v        # run the autograder locally
git add a1.py
git commit -m "Implement is_prime"
git push                # GitHub runs the same tests (see the Actions tab)
```

Commit after each function or two. Your commit history is part of your grade.

## Grading (100 points)

| Part | Points |
| --- | --- |
| Autograder tests (12 functions, equal weight) | 80 |
| Code quality: clear names, no copy-paste, `uv run ruff check .` clean | 10 |
| At least 6 meaningful commits | 10 |

## Rules

- Do not edit anything in `tests/`.
- You may ask an AI tool to **explain** a concept or an error. Code you submit must be your own.
  You may be asked to explain any line.
