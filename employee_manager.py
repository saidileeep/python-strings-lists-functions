
# Employee Management System using Dictionaries

employees = []

# Function to add an employee
def add_employee():
    emp_id = input("Enter Employee ID: ")

    for employee in employees:
        if employee["id"] == emp_id:
            print("Employee ID already exists!")
            return

    name = input("Enter Employee Name: ").strip()

    if name == "":
        print("Employee name cannot be empty.")
        return

    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)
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
            print("Employee removed successfully.")
            return

    print("Employee not found.")


# Function to display employee count
def total_employees():
    print("Total Employees:", len(employees))


# Main menu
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
