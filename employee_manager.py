
employees = []

# Function to add employee
def add_employee():
    name = input("Enter employee name: ").strip()

    if name == "":
        print("Employee name cannot be empty.")

    elif name.lower() in [emp.lower() for emp in employees]:
        print("Employee already exists.")

    else:
        employees.append(name)
        print("Employee added successfully.")


# Function to view all employees
def view_employees():
    if len(employees) == 0:
        print("No employees found.")

    else:
        print("\nEmployee List:")
        for name in employees:
            print(name)


# Function to search employee
def search_employee():
    name = input("Enter employee name to search: ").strip()

    for emp in employees:
        if emp.lower() == name.lower():
            print("Employee found:", emp)
            return

    print("Employee not found.")


# Function to remove employee
def remove_employee():
    name = input("Enter employee name to remove: ").strip()

    for emp in employees:
        if emp.lower() == name.lower():
            employees.remove(emp)
            print("Employee removed successfully.")
            return

    print("Employee not found.")


# Function to display employee count
def employee_count():
    print("Total employees:", len(employees))


# Main program
while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add employee")
    print("2. View all employees")
    print("3. Search employee")
    print("4. Remove employee")
    print("5. Display total employee count")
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
        employee_count()

    elif choice == "6":
        print("Thank you! Exiting Employee Management System.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
