# Title: Assignment08 - Data Classes
# Author: Mahmoud Bza | Date: 2026-11-22 | Activity: Employee data objects and validation
"""Classes representing people and employee performance reviews."""
from datetime import date


class Person:
    """Represent a person with alphabetic first and last names."""
    def __init__(self, first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    @property
    def first_name(self) -> str:
        """Return the first name in title case."""
        return self._first_name.title()

    @first_name.setter
    def first_name(self, value: str) -> None:
        """Validate and set the first name."""
        if not isinstance(value, str) or (value and not value.isalpha()):
            raise ValueError("The first name should contain letters only.")
        self._first_name = value

    @property
    def last_name(self) -> str:
        """Return the last name in title case."""
        return self._last_name.title()

    @last_name.setter
    def last_name(self, value: str) -> None:
        """Validate and set the last name."""
        if not isinstance(value, str) or (value and not value.isalpha()):
            raise ValueError("The last name should contain letters only.")
        self._last_name = value

    def __str__(self) -> str:
        """Return names in comma-separated form."""
        return f"{self.first_name},{self.last_name}"


class Employee(Person):
    """Represent an employee with a dated rating from 1 to 5."""
    def __init__(self, first_name: str = "", last_name: str = "",
                 review_date: date = date(1900, 1, 1), review_rating: int = 3):
        super().__init__(first_name, last_name)
        self.review_date = review_date
        self.review_rating = review_rating

    @property
    def review_date(self) -> date:
        """Return the review date as a datetime.date object."""
        return self._review_date

    @review_date.setter
    def review_date(self, value: date) -> None:
        """Validate a real date or an ISO 8601 string."""
        if isinstance(value, str):
            try:
                value = date.fromisoformat(value)
            except ValueError as error:
                raise ValueError("Review date must use YYYY-MM-DD and be valid.") from error
        if not isinstance(value, date) or isinstance(value, __import__('datetime').datetime):
            raise ValueError("Review date must be a valid date.")
        self._review_date = value

    @property
    def review_rating(self) -> int:
        """Return the integer review rating."""
        return self._review_rating

    @review_rating.setter
    def review_rating(self, value: int) -> None:
        """Accept only whole-number ratings 1 through 5."""
        if isinstance(value, bool) or not isinstance(value, int) or value not in (1, 2, 3, 4, 5):
            raise ValueError("Review rating must be an integer from 1 to 5.")
        self._review_rating = value

    def __str__(self) -> str:
        """Return the employee review as comma-separated values."""
        return f"{super().__str__()},{self.review_date.isoformat()},{self.review_rating}"
