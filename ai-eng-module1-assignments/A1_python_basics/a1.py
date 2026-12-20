"""Assignment A1: Python basics problem set.

Write the body of all 12 functions. Each docstring explains exactly what to return.
Check your work as often as you like:

    uv run pytest

Rules: no imports except `math` (already imported). Do not change function names or parameters.
"""

import math


def bmi(weight_kg: float, height_m: float) -> float:
    """Body mass index = weight / height squared, rounded to 1 decimal place.

    >>> bmi(70, 1.75)
    22.9
    """
    # TODO: write your code here
    raise NotImplementedError


def bmi_category(bmi_value: float) -> str:
    """'Underweight' below 18.5, 'Normal' below 25, 'Overweight' below 30, else 'Obese'."""
    # TODO: write your code here
    raise NotImplementedError


def is_leap_year(year: int) -> bool:
    """A leap year is divisible by 4, except years divisible by 100,
    unless they are also divisible by 400. (2000 yes, 1900 no, 2024 yes.)
    """
    # TODO: write your code here
    raise NotImplementedError


def celsius_to_fahrenheit(celsius: float) -> float:
    """C * 9/5 + 32, rounded to 1 decimal place."""
    # TODO: write your code here
    raise NotImplementedError


def seconds_to_hms(total_seconds: int) -> str:
    """Format seconds as 'HH:MM:SS' with leading zeros.

    >>> seconds_to_hms(3725)
    '01:02:05'
    """
    # TODO: write your code here
    raise NotImplementedError


def is_prime(n: int) -> bool:
    """True if n is a prime number. Numbers below 2 are not prime.
    Only test divisors up to the square root of n (math.isqrt helps).
    """
    # TODO: write your code here
    raise NotImplementedError


def count_words(sentence: str) -> int:
    """Number of words separated by whitespace. Extra spaces must not count as words."""
    # TODO: write your code here
    raise NotImplementedError


def reverse_words(sentence: str) -> str:
    """Reverse the ORDER of the words, joined by single spaces.

    >>> reverse_words("learn python first")
    'first python learn'
    """
    # TODO: write your code here
    raise NotImplementedError


def format_name(full_name: str) -> str:
    """Return 'LASTNAME, Firstname', e.g. '  ayesha   KHAN ' -> 'KHAN, Ayesha'.

    Use the first word as the first name and the last word as the last name.
    If there is only one word, return it capitalised, e.g. 'zain' -> 'Zain'.
    """
    # TODO: write your code here
    raise NotImplementedError


def zakat_due(savings: float, nisab: float) -> float:
    """Zakat is 2.5% of savings if savings are at or above the nisab threshold,
    otherwise 0. Round to 2 decimal places.
    """
    # TODO: write your code here
    raise NotImplementedError


def electricity_bill(units: int) -> float:
    """Tiered tariff: the first 100 units cost Rs 10 each, the next 100 units (101-200)
    cost Rs 15 each, and every unit above 200 costs Rs 20. Return the total in rupees.

    >>> electricity_bill(250)
    3500.0
    """
    # TODO: write your code here
    raise NotImplementedError


def caesar_cipher(text: str, shift: int) -> str:
    """Shift every letter by `shift` places in the alphabet, wrapping around after z.
    Keep upper/lower case. Leave other characters (spaces, digits, !) unchanged.
    A negative shift decodes.

    >>> caesar_cipher("Hello, AI!", 3)
    'Khoor, DL!'
    """
    # TODO: write your code here
    raise NotImplementedError
