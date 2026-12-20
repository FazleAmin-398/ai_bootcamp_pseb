# Assignment A5: Book search API client

**Covers:** Sunday, APIs and HTTP (requests, errors, timeouts, retries, .env settings)
**Due:** 14 days after the weekend · **Work:** individual

## Your task

Build a command-line client for the free [Open Library](https://openlibrary.org/developers/api)
search API. It searches for books, prints results, and saves picks to `reading_list.json`.

Try the API in your browser first:
<https://openlibrary.org/search.json?q=clean+code&limit=5>

### Setup

```bash
uv sync
cp .env.example .env        # Windows: copy .env.example .env
# edit .env and put your real email
```

Open Library asks programs to identify themselves with a contact email in the `User-Agent`
header. Your email is personal configuration, so it lives in `.env`, which is never committed.
This is the same pattern you will use for every LLM API key later in the course.

### Part 1 (autograded): `book_client.py`

| Function | What it practises |
| --- | --- |
| `load_contact_email` | reading settings from `.env` |
| `build_headers`, `search_params` | building a request, validating input |
| `fetch_json` | timeouts, status codes, **retries with exponential backoff** |
| `parse_books` | navigating JSON, handling missing fields |
| `format_book` | clean output, edge cases |
| `add_to_reading_list` | JSON file storage, avoiding duplicates |

```bash
uv run pytest -v
```

### Part 2 (graded by hand): `main()`

`uv run python book_client.py "deep learning"` must print numbered results, let the user
save one, and **never** show a traceback: test it with no internet, an empty query, and a
missing `.env`.

## Grading (100 points)

| Part | Points |
| --- | --- |
| Autograder tests | 65 |
| `main()` works and handles errors gracefully | 15 |
| No secrets committed (`.env` absent from every commit) | 10 |
| Code quality and commits (at least 8) | 10 |

A committed `.env` file costs the full 10 points, even if you delete it later: it stays
in the history.
