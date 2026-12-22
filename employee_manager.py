import json
import os

# JSON file name
FILE_NAME = "employees.json"

# Employee records
employees = []

json_file_corrupted = False 

# Function to save employee records


def save_employees():
    global json_file_corrupted, employees

    if json_file_corrupted:
        print("Cannot save records because employees.json is corrupted.")
        return

    with open(FILE_NAME, "w") as file:
        json.dump(employees, file, indent=4)

    print("Employee records saved successfully!")



# Function to load employee records


def load_employees():
    global employees, json_file_corrupted

    try:
        with open(FILE_NAME, "r") as file:
            employees = json.load(file)

        print("Employee records loaded successfully!")
        return employees

    except FileNotFoundError:
        employees = []
        print("No saved records found. Starting with an empty list.")
        return employees

    except json.JSONDecodeError:
        employees = []
        json_file_corrupted = True
        print("Error: employees.json contains invalid JSON data.")
        print("The corrupted file will not be overwritten.")
        return employees




def validate_required(value):
    value = value.strip()

    if not value:
        raise ValueError("This field cannot be empty")

    return value


def validate_salary(text):
    try:
        salary = float(text)
    except ValueError:
        raise ValueError("Salary must be a number")

    if salary < 0:
        raise ValueError("Salary cannot be negative")

    return salary


def id_exists(employees, emp_id):
    for employee in employees:
        if str(employee["id"]) == str(emp_id):
            return True

    return False




# Function to add an employee

def add_employee():

    while True:
        try:
            emp_id = validate_required(input("Enter Employee ID: "))

            if id_exists(employees, emp_id):
                print("Employee ID already exists!")
                return

            break

        except ValueError as e:
            print(e)

    while True:
        try:
            name = validate_required(input("Enter Employee Name: "))
            break
        except ValueError as e:
            print(e)

    while True:
        try:
            department = validate_required(input("Enter Department: "))
            break
        except ValueError as e:
            print(e)

    while True:
        try:
            salary = validate_salary(input("Enter Salary: "))
            break
        except ValueError as e:
            print(e)

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)
    save_employees()

    print("Employee added successfully!")


# Function to view all employees
def view_employees():
    if not employees:
        print("No employees found.")
        return

    for employee in employees:
        print("\nEmployee Details:")
        print("ID:", employee["id"])
        print("Name:", employee["name"])
        print("Department:", employee["department"])
        print("Salary:", employee["salary"])


# Function to search an employee
def search_employee():
    emp_id = input("Enter Employee ID to search: ")

    for employee in employees:
        if employee["id"] == emp_id:
            print("Employee found.")
            print("ID:", employee["id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Salary:", employee["salary"])
            return

    print("Employee not found.")


# Function to remove an employee
def remove_employee():
    emp_id = input("Enter Employee ID to remove: ")

    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            save_employees()
            print("Employee removed successfully.")
            return

    print("Employee not found.")


# Function to display employee count
def total_employees():
    print("Total Employees:", len(employees))



# Main program

if __name__ == "__main__":

    employees = load_employees()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search Employee")
        print("4. Remove Employee")
        print("5. Display Total Employee Count")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            search_employee()

        elif choice == "4":
            remove_employee()

        elif choice == "5":
            total_employees()

        elif choice == "6":
            print("Exiting Employee Management System. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")
