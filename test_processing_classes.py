# Title: Assignment08 - Processing Tests
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: JSON round-trip and file errors
"""Unit tests for persistence of employee ratings."""
import json
import tempfile
import unittest
from pathlib import Path
from data_classes import Employee
from processing_classes import FileProcessor


class TestFileProcessor(unittest.TestCase):
    """Check conversion and error handling with temporary files."""
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "ratings.json")
            data = [Employee("John", "Doe", "2026-11-22", 4),
                    Employee("Jane", "Doe", "2026-11-21", 5)]
            self.assertTrue(FileProcessor.write_employee_data_to_file(path, data))
            with open(path, encoding="utf-8") as file:
                stored = json.load(file)
            self.assertEqual(len(stored), 2)
            self.assertEqual(stored[0]["ReviewRating"], 4)
            loaded = FileProcessor.read_employee_data_from_file(path, [], Employee)
            self.assertEqual([str(x) for x in loaded], [str(x) for x in data])

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(FileProcessor.read_employee_data_from_file(
                str(Path(directory) / "missing.json"), [], Employee), [])

    def test_malformed_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text("not json", encoding="utf-8")
            self.assertEqual(FileProcessor.read_employee_data_from_file(str(path), [], Employee), [])

    def test_write_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertFalse(FileProcessor.write_employee_data_to_file(
                str(Path(directory) / "missing" / "ratings.json"), [Employee()]))


if __name__ == "__main__":
    unittest.main()
