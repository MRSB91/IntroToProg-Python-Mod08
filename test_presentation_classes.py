# Title: Assignment08 - Presentation Tests
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: Unit tests for IO
"""Unit tests for terminal input and output functions."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
from data_classes import Employee
from presentation_classes import IO


class TestIO(unittest.TestCase):
    """Check menu, validation, review entry, and formatted results."""
    def test_output_menu(self):
        out = io.StringIO()
        with redirect_stdout(out):
            IO.output_menu("Sample Menu")
        self.assertIn("Sample Menu", out.getvalue())

    def test_valid_choice(self):
        with patch("builtins.input", return_value="2"):
            self.assertEqual(IO.input_menu_choice(), "2")

    def test_invalid_choice(self):
        with patch("builtins.input", return_value="9"), redirect_stdout(io.StringIO()):
            self.assertEqual(IO.input_menu_choice(), "")

    def test_add_employee(self):
        with patch("builtins.input", side_effect=["Amy", "Lee", "2026-11-22", "5"]), redirect_stdout(io.StringIO()):
            employees = IO.input_employee_data([], Employee)
        self.assertEqual(len(employees), 1)
        self.assertEqual(employees[0].review_rating, 5)

    def test_reject_bad_rating(self):
        with patch("builtins.input", side_effect=["Amy", "Lee", "2026-11-22", "7"]), redirect_stdout(io.StringIO()):
            self.assertEqual(IO.input_employee_data([], Employee), [])

    def test_reject_bad_first_name(self):
        with patch("builtins.input", return_value="123"), redirect_stdout(io.StringIO()):
            self.assertEqual(IO.input_employee_data([], Employee), [])

    def test_output_rating(self):
        out = io.StringIO()
        with redirect_stdout(out):
            IO.output_employee_data([Employee("Amy", "Lee", "2026-11-22", 5)])
        self.assertIn("5 (Leading)", out.getvalue())


if __name__ == "__main__":
    unittest.main()
