# Title: Assignment08 - Data Tests
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: Unit tests for data classes
"""Unit tests of employee object validation and formatting."""
import unittest
from datetime import date
from data_classes import Person, Employee


class TestDataClasses(unittest.TestCase):
    """Check employee and person properties and inheritance."""
    def test_person_defaults(self):
        self.assertEqual(str(Person()), ",")

    def test_person_normalizes_case(self):
        self.assertEqual(str(Person("john", "doe")), "John,Doe")

    def test_invalid_first_name(self):
        with self.assertRaises(ValueError):
            Person("123", "Doe")

    def test_invalid_last_name(self):
        with self.assertRaises(ValueError):
            Person("John", "2")

    def test_employee_inheritance(self):
        self.assertIsInstance(Employee(), Person)

    def test_employee_defaults(self):
        employee = Employee()
        self.assertEqual(employee.review_date, date(1900, 1, 1))
        self.assertEqual(employee.review_rating, 3)

    def test_employee_str(self):
        self.assertEqual(str(Employee("amy", "lee", "2026-11-22", 5)), "Amy,Lee,2026-11-22,5")

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            Employee("Amy", "Lee", "2026-02-30", 3)

    def test_invalid_rating(self):
        for rating in (0, 6, "3", 3.0, True):
            with self.subTest(rating=rating), self.assertRaises(ValueError):
                Employee("Amy", "Lee", "2026-11-22", rating)


if __name__ == "__main__":
    unittest.main()
