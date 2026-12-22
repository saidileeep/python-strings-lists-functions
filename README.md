
# Employee Management System

## Description
A terminal-based Python application to manage employee names.

## Features
- Add employee names.
- View all employees.
- Search employees.
- Remove employees.
- Display total employee count.
- Prevent empty and duplicate names.
- Case-insensitive employee searching.
- Handle invalid menu choices.

## Technologies Used
- Python
- Lists
- Functions
- Loops
- Conditional Statements

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

   python employee_manager.py

4. Select an option from the menu.

## Files
- employee_manager.py – Main application.
- README.md – Project description and instructions.
- TESTING.md – Testing scenarios and results.



## Employee Data Persistence Using JSON

The Employee Management System uses a JSON file to store employee records permanently.

### Features
- Automatically saves employee records when adding or removing employees.
- Loads saved employee records when the application starts.
- Stores employee details in `employees.json`.
- Starts with an empty employee list if the JSON file does not exist.

### How to Run

```bash
python employee_manager.py
```

### Data File

`employees.json` stores employee ID, name, department, and salary.