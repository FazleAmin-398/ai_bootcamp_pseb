"""Assignment A2: contact book.

Part 1: write the functions below (checked by `uv run pytest`).
Part 2: write main(), a menu-driven program that uses them (graded by hand).

A contact is a dict: {"name": "Ali Khan", "phone": "03001234567", "email": "ali@example.com"}
"""

import json
from pathlib import Path

DATA_FILE = Path("contacts.json")


def is_valid_phone(phone: str) -> bool:
    """A valid Pakistani mobile number has exactly 11 digits and starts with '03'.
    Spaces and dashes are NOT allowed here (clean the input before calling this).
    """
    # TODO: write your code here
    raise NotImplementedError


def is_valid_email(email: str) -> bool:
    """Simple check: exactly one '@', something before it, and a '.' somewhere after it
    with at least one character on each side of that '.'. No spaces allowed.
    """
    # TODO: write your code here
    raise NotImplementedError


def clean_phone(raw: str) -> str:
    """Remove spaces and dashes, e.g. '0300-123 4567' -> '03001234567'."""
    # TODO: write your code here
    raise NotImplementedError


def add_contact(contacts: list[dict], name: str, phone: str, email: str) -> dict:
    """Validate and add a contact; return the new contact dict.

    - Strip spaces from name and email; clean the phone with clean_phone.
    - Raise ValueError if the name is empty, the phone or email is invalid,
      or another contact already has this phone number.
    """
    # TODO: write your code here
    raise NotImplementedError


def search_contacts(contacts: list[dict], term: str) -> list[dict]:
    """Contacts whose name (case-insensitive) or phone contains term."""
    # TODO: write your code here
    raise NotImplementedError


def update_contact(
    contacts: list[dict], phone: str, name: str | None = None, email: str | None = None
) -> dict:
    """Change the name and/or email of the contact with this phone; return it.

    Arguments left as None are not changed. Raise ValueError if no contact has this phone,
    or if the new name is empty, or the new email is invalid.
    """
    # TODO: write your code here
    raise NotImplementedError


def delete_contact(contacts: list[dict], phone: str) -> dict:
    """Remove the contact with this phone and return it. Raise ValueError if not found."""
    # TODO: write your code here
    raise NotImplementedError


def sorted_by_name(contacts: list[dict]) -> list[dict]:
    """A NEW list sorted by name, case-insensitive. Do not change the original list."""
    # TODO: write your code here
    raise NotImplementedError


def save_contacts(contacts: list[dict], path: Path) -> None:
    """Save as JSON with indent=2."""
    # TODO: write your code here
    raise NotImplementedError


def load_contacts(path: Path) -> list[dict]:
    """Load from JSON. Missing file -> []. Corrupt file -> raise ValueError."""
    # TODO: write your code here
    raise NotImplementedError


def main() -> None:
    """Part 2 (graded by hand): a menu loop with these options:

    1) List all (sorted by name)  2) Add  3) Search  4) Update  5) Delete  6) Quit

    Load contacts at the start and save after every change. Catch ValueError and show the
    message, so a typo never crashes the program.
    """
    # TODO: write your code here
    raise NotImplementedError


if __name__ == "__main__":
    main()
