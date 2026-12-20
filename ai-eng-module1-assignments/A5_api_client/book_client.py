"""Assignment A5: Open Library book search client.

Search for books with the free Open Library API, show results, and save a reading list.

    uv run pytest -v                         # autograder (offline, uses saved samples)
    uv run python book_client.py "clean code"   # real search

API: https://openlibrary.org/search.json?q=clean+code&limit=5
Open Library asks apps to send a User-Agent header with a contact email. Your email is a
setting that must NOT be committed, so it lives in a .env file (see .env.example).
"""

import json
import os
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

SEARCH_URL = "https://openlibrary.org/search.json"
TIMEOUT_SECONDS = 10
RETRY_STATUSES = {429, 500, 502, 503, 504}


def load_contact_email() -> str:
    """Load .env with load_dotenv(), then return os.environ["OPENLIBRARY_CONTACT"].

    If the variable is missing or empty, raise RuntimeError with a message telling the
    user to copy .env.example to .env and fill it in.
    """
    # TODO: write your code here
    raise NotImplementedError


def build_headers(contact_email: str) -> dict:
    """Return {"User-Agent": "AIEngCourseBookClient/1.0 (<contact_email>)"}."""
    # TODO: write your code here
    raise NotImplementedError


def search_params(query: str, limit: int = 5) -> dict:
    """Query parameters: q = the query with surrounding spaces removed, and limit.
    Raise ValueError if the query is empty, or limit is not between 1 and 50.
    """
    # TODO: write your code here
    raise NotImplementedError


def fetch_json(url: str, params: dict, headers: dict, retries: int = 3, sleep=time.sleep) -> dict:
    """GET with a timeout and return the JSON body.

    If the response status is in RETRY_STATUSES, or requests raises ConnectionError or
    Timeout, wait and try again: sleep(1), then sleep(2), then sleep(4)... (exponential backoff),
    for at most `retries` attempts in total. After the last failed attempt, raise the error
    (for a bad status use response.raise_for_status()). Other 4xx statuses (like 404) are not
    retried: raise immediately with raise_for_status().

    `sleep` is a parameter so the tests can pass a fake that doesn't really wait.
    """
    # TODO: write your code here
    raise NotImplementedError


def parse_books(data: dict) -> list[dict]:
    """Turn a search response into a list of simple dicts:

        {"title": str, "authors": list[str], "year": int | None, "key": str}

    Use doc["title"], doc.get("author_name", []), doc.get("first_publish_year"), doc["key"].
    Skip any doc that has no "title".
    """
    # TODO: write your code here
    raise NotImplementedError


def format_book(index: int, book: dict) -> str:
    """One line, e.g. '1. Clean Code - Robert C. Martin (2008)'.
    Several authors are joined with ', '. No authors -> 'Unknown author'. No year -> '(n.d.)'.
    """
    # TODO: write your code here
    raise NotImplementedError


def add_to_reading_list(book: dict, path: Path) -> bool:
    """Append the book to a JSON list in `path` (create the file if needed).
    Return False and do NOT add it if a book with the same key is already there; else True.
    """
    # TODO: write your code here
    raise NotImplementedError


def main() -> None:
    """Part 2 (graded by hand): search for the query given on the command line (or ask for
    one), print numbered results with format_book, let the user pick a number to save to
    reading_list.json, and handle every error with a friendly message (no tracebacks).
    """
    # TODO: write your code here
    raise NotImplementedError


if __name__ == "__main__":
    main()
