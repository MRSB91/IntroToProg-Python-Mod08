# Title: Assignment08 - Processing Classes
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: Read/write employee JSON
"""Processing layer for employee review data persistence."""
import json
from data_classes import Employee


class FileProcessor:
    """Convert between JSON dictionaries and Employee objects."""
    @staticmethod
    def read_employee_data_from_file(file_name: str, employee_data: list, employee_type: object) -> list:
        """Read saved employee reviews into a list of Employee instances."""
        try:
            with open(file_name, "r", encoding="utf-8") as file:
                rows = json.load(file)
            if not isinstance(rows, list):
                raise ValueError("The JSON root must be a list.")
            new_employees = [employee_type(row["FirstName"], row["LastName"],
                                           row["ReviewDate"], row["ReviewRating"]) for row in rows]
            employee_data.extend(new_employees)
        except (OSError, ValueError, TypeError, KeyError) as error:
            from presentation_classes import IO
            IO.output_error_messages("Unable to load employee reviews.", error)
        return employee_data

    @staticmethod
    def write_employee_data_to_file(file_name: str, employee_data: list) -> bool:
        """Write a list of Employee objects as JSON records."""
        try:
            rows = [{"FirstName": item.first_name, "LastName": item.last_name,
                     "ReviewDate": item.review_date.isoformat(), "ReviewRating": item.review_rating}
                    for item in employee_data]
            with open(file_name, "w", encoding="utf-8") as file:
                json.dump(rows, file, indent=2)
            return True
        except (OSError, TypeError, ValueError, AttributeError) as error:
            from presentation_classes import IO
            IO.output_error_messages("Unable to save employee reviews.", error)
            return False
