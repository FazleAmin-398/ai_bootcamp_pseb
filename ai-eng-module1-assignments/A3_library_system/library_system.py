"""Assignment A3: library management system (classes, inheritance, composition).

Write every method marked TODO, then run:  uv run pytest -v

Design:
    LibraryItem (abstract)        -> Book, DVD          (inheritance: "is a")
    Book                          -> EBook
    Library HAS items, members and loans                (composition: "has a")
    Loan is a dataclass that links one item to one member
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import date, timedelta


class LibraryItem(ABC):
    """Anything the library lends."""

    def __init__(self, item_id: str, title: str) -> None:
        """Store item_id and title. Raise ValueError if either is empty after strip()."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    @abstractmethod
    def loan_days(self) -> int:  # keep
        """How many days the item may be borrowed."""

    @property
    @abstractmethod
    def daily_fine(self) -> float:  # keep
        """Fine in rupees for each day late."""

    def __str__(self) -> str:
        """e.g. "[B1] Clean Code (Book)": the id in brackets, the title, the class name."""
        # TODO: write your code here
        raise NotImplementedError


class Book(LibraryItem):
    def __init__(self, item_id: str, title: str, author: str) -> None:
        """Reuse LibraryItem's __init__ with super(), then store author."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    def loan_days(self) -> int:
        """Books: 14 days."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    def daily_fine(self) -> float:
        """Books: Rs 20 per day late."""
        # TODO: write your code here
        raise NotImplementedError


class EBook(Book):
    @property
    def loan_days(self) -> int:
        """E-books: 21 days."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    def daily_fine(self) -> float:
        """E-books expire automatically, so there is never a fine: 0."""
        # TODO: write your code here
        raise NotImplementedError


class DVD(LibraryItem):
    def __init__(self, item_id: str, title: str, minutes: int) -> None:
        """Reuse LibraryItem's __init__, then store minutes (raise ValueError if <= 0)."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    def loan_days(self) -> int:
        """DVDs: 7 days."""
        # TODO: write your code here
        raise NotImplementedError

    @property
    def daily_fine(self) -> float:
        """DVDs: Rs 50 per day late."""
        # TODO: write your code here
        raise NotImplementedError


@dataclass
class Member:
    member_id: str
    name: str
    max_loans: int = 3


@dataclass
class Loan:
    item: LibraryItem
    member: Member
    start: date
    returned_on: date | None = None

    @property
    def due(self) -> date:
        """start + the item's loan_days."""
        # TODO: write your code here
        raise NotImplementedError

    def is_overdue(self, today: date) -> bool:
        """True if not yet returned and today is after the due date."""
        # TODO: write your code here
        raise NotImplementedError

    def fine(self, on: date) -> float:
        """Days late on the given date (0 if not late) * the item's daily_fine."""
        # TODO: write your code here
        raise NotImplementedError


class Library:
    def __init__(self) -> None:
        """Start with: self.items (dict id -> item), self.members (dict id -> member),
        self.loans (list of Loan).
        """
        # TODO: write your code here
        raise NotImplementedError

    def add_item(self, item: LibraryItem) -> None:
        """Add an item. Raise ValueError if its item_id is already used."""
        # TODO: write your code here
        raise NotImplementedError

    def add_member(self, member: Member) -> None:
        """Add a member. Raise ValueError if the member_id is already used."""
        # TODO: write your code here
        raise NotImplementedError

    def active_loans(self) -> list[Loan]:
        """Loans not yet returned."""
        # TODO: write your code here
        raise NotImplementedError

    def is_available(self, item_id: str) -> bool:
        """True if no active loan uses this item."""
        # TODO: write your code here
        raise NotImplementedError

    def checkout(self, item_id: str, member_id: str, today: date) -> Loan:
        """Lend an item and return the new Loan. Raise ValueError if:
        the item or member does not exist, the item is already on loan,
        or the member already has max_loans active loans.
        """
        # TODO: write your code here
        raise NotImplementedError

    def return_item(self, item_id: str, today: date) -> float:
        """Close the active loan for this item and return the fine owed.
        Raise ValueError if the item is not on loan.
        """
        # TODO: write your code here
        raise NotImplementedError

    def loans_for(self, member_id: str) -> list[Loan]:
        """Active loans of one member."""
        # TODO: write your code here
        raise NotImplementedError

    def overdue(self, today: date) -> list[Loan]:
        """Active loans that are overdue today, the most overdue first (earliest due date)."""
        # TODO: write your code here
        raise NotImplementedError

    def search(self, term: str) -> list[LibraryItem]:
        """Items whose title contains term (case-insensitive), sorted by title."""
        # TODO: write your code here
        raise NotImplementedError
