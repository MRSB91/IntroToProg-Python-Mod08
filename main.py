# Title: Assignment08 - Main Application
# Author: Mahmoud Bza | Date: 2026-12-06 | Activity: Coordinate multi-module program
"""Entry point of the employee ratings application."""
from data_classes import Employee
from processing_classes import FileProcessor
from presentation_classes import IO

FILE_NAME: str = "EmployeeRatings.json"
MENU: str = '''
---- Employee Ratings ------------------------------

  Select from the following menu:

      1. Show current employee rating data.

      2. Enter new employee rating data.

      3. Save data to a file.

      4. Exit the program.

--------------------------------------------------
'''

employees: list = []
menu_choice = ''


def main() -> None:
    """Load reviews and loop through the four menu choices."""
    global employees, menu_choice
    employees = FileProcessor.read_employee_data_from_file(FILE_NAME, [], Employee)
    while menu_choice != "4":
        IO.output_menu(MENU)
        menu_choice = IO.input_menu_choice()
        if menu_choice == "1":
            IO.output_employee_data(employees)
        elif menu_choice == "2":
            employees = IO.input_employee_data(employees, Employee)
        elif menu_choice == "3":
            if FileProcessor.write_employee_data_to_file(FILE_NAME, employees):
                print(f"Data was saved to the {FILE_NAME} file.")
                IO.output_employee_data(employees)
        elif menu_choice == "4":
            print("Program Ended")
            break

if __name__ == "__main__":
    main()
