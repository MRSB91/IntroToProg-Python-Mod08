# Title: Assignment08 - Presentation Classes
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: Menus, entry, and error messages
"""Presentation layer for the employee ratings application."""


class IO:
    """Handle user input, display output, and report errors."""
    @staticmethod
    def output_error_messages(message: str, error: Exception = None) -> None:
        """Print a user-friendly error and optional technical details."""
        print(message)
        if error is not None:
            print(f"-- Technical Error Message -- {error}")

    @staticmethod
    def output_menu(menu: str) -> None:
        """Display the main menu."""
        print(menu)

    @staticmethod
    def input_menu_choice() -> str:
        """Read and validate a menu choice."""
        try:
            choice = input("Enter your menu choice number: ").strip()
            if choice not in ("1", "2", "3", "4"):
                raise ValueError("Please choose only 1, 2, 3, or 4.")
            return choice
        except ValueError as error:
            IO.output_error_messages("Invalid menu selection.", error)
            return ""

    @staticmethod
    def output_employee_data(employee_data: list) -> None:
        """Show employee ratings with labels and review dates."""
        labels = {5: "Leading", 4: "Strong", 3: "Solid",
                  2: "Building", 1: "Not Meeting Expectations"}
        print("-" * 56)
        if not employee_data:
            print("There are no employee reviews to display.")
        for employee in employee_data:
            print(f"{employee.first_name} {employee.last_name} | "
                  f"{employee.review_date.isoformat()} | "
                  f"{employee.review_rating} ({labels[employee.review_rating]})")
        print("-" * 56)

    @staticmethod
    def input_employee_data(employee_data: list, employee_type: object) -> list:
        """Collect, validate, and append one Employee instance."""
        try:
            first_name = input("What is the employee's first name? ").strip()
            if not first_name or not first_name.isalpha():
                raise ValueError("First name must contain letters only.")
            last_name = input("What is the employee's last name? ").strip()
            if not last_name or not last_name.isalpha():
                raise ValueError("Last name must contain letters only.")
            review_date = input("What is their review date (YYYY-MM-DD)? ").strip()
            rating = int(input("What is their review rating (1-5)? ").strip())
            employee = employee_type(first_name, last_name, review_date, rating)
            employee_data.append(employee)
            print(f"Review registered: {employee}")
        except ValueError as error:
            IO.output_error_messages("Invalid employee review data.", error)
        return employee_data
