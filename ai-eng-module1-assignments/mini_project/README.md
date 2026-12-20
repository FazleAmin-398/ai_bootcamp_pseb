# Module 1 mini-project: Reading list tracker

**Teams of 2** · **About 12 hours each** · **Kickoff:** Sunday 4:15 · **Due:** 21 days after the weekend

Build a command-line app that lets a reader search for books through the Open Library API,
save them to a personal reading list stored in SQLite, track reading progress, and see
simple statistics.

This project brings together everything from Module 1: Python, OOP, files and errors, Git
and GitHub, APIs, SQL and testing. In Module 9 you will turn it into a web API with FastAPI,
so build it cleanly.

## Required features

1. **Search** Open Library by title or author and show the top results (title, authors, year).
2. **Save** a result to the reading list, with status `want_to_read`.
3. **Update progress:** change status to `reading` or `finished`; record pages read and a rating (1-5) when finished.
4. **List** the reading list, filtered by status.
5. **Stats:** books finished, average rating, most-read author, pages read this month.
6. **Remove** a book from the list.

### Alternative themes (same requirements, ask your instructor first)

- **Movie watchlist** using a public film API.
- **Expense tracker** with a currency-conversion API: expenses stored in any currency, reports in PKR.

## Technical requirements

| Area | Requirement |
| --- | --- |
| Structure | A package with separate modules, e.g. `models.py`, `api_client.py`, `storage.py`, `cli.py` |
| OOP | At least 3 classes; at least one `@dataclass`; type hints on all functions |
| Database | SQLite with at least 2 related tables (e.g. `books` and `reading_entries`); **only `?` placeholders** |
| API | Timeout on every request; friendly errors when offline; contact email or keys in `.env` |
| Tests | At least **10** pytest tests, all passing; API calls mocked (no internet in tests) |
| Quality | `uv run ruff check .` clean; no function longer than about 30 lines |
| Git | At least 15 commits from **both** members; work merged through pull requests with reviews |
| Docs | README: what it does, setup from a fresh clone, usage examples, how to run tests, authors |

### Suggested layout

```
reading-tracker/
├── pyproject.toml
├── README.md
├── .env.example
├── .gitignore
├── src/reading_tracker/
│   ├── __init__.py
│   ├── models.py        # dataclasses: Book, ReadingEntry, Status (Enum)
│   ├── api_client.py    # Open Library search (reuse your A5 code!)
│   ├── storage.py       # SQLite: create tables, save, update, query
│   ├── stats.py         # statistics functions
│   └── cli.py           # menu or argparse commands
└── tests/
    ├── test_models.py
    ├── test_storage.py  # use ":memory:" databases
    ├── test_api_client.py
    └── test_stats.py
```

## Timeline

| When | Milestone |
| --- | --- |
| Sunday, before 5:00 | Team formed, repo created, branch protection on, README stub, plan of who builds what |
| Day 10 | Models and storage working with tests |
| Day 17 | API search and CLI working end to end |
| Day 21 | Final code, a 5-minute recorded demo, peer review issue; then a 10-minute online viva |

## Rubric (100 points)

| Criterion | Points | Full marks | Low marks |
| --- | --- | --- | --- |
| Works as required | 25 | All 6 features work from a fresh clone using the README | Crashes, or only runs on the author's laptop |
| Code quality | 20 | Clear modules and classes, short functions, type hints, ruff clean | Long functions, copy-paste, unclear names |
| Testing | 15 | 10+ meaningful tests incl. edge cases and mocked API; all pass | Few tests, or tests that check nothing real |
| Git and collaboration | 10 | Small clear commits from both; PRs with review comments | One big commit; one person did everything |
| Documentation | 10 | README lets a stranger set up and use it in 5 minutes | Missing or vague README |
| Demo and viva | 20 | Both members explain and change their own code confidently | Cannot explain the submitted code |

The demo and viva are graded per person. Your grade can differ from your partner's.
