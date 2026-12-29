from employee_repository import EmployeeRepository
from employee import Employee
from employee_manager import validate_required, validate_salary

repo = EmployeeRepository()

def add_employee():

    # Employee ID validation
    while True:
        try:
            emp_id = validate_required(input("Enter employee ID: "))

            if repo.find(emp_id) is not None:
                print("Employee ID already exists!")
                continue
            break

        except ValueError as e:
            print(e)

    # Employee name validation
    while True:
        try:
            name = validate_required(input("Enter employee name: "))
            break
        except ValueError as e:
            print(e)

    # Department validation
    while True:
        try:
            department = validate_required(input("Enter department: "))
            break
        except ValueError as e:
            print(e)

    # Salary validation
    while True:
        try:
            salary = validate_salary(input("Enter salary: "))
            break
        except ValueError as e:
            print(e)
    employee = Employee(emp_id, name, department, salary)

    if repo.add(employee):
        print("Employee added successfully!")
    else:
        print("Employee ID already exists!")

def view_employees():
    records = repo.get_all()
    if not records:
        print("No employees found.")
    else:
        for employee in records:

            employee.display()
            print("--------------------")


def search_employee():
    emp_id = input("Enter employee ID: ").strip()

    employee = repo.find(emp_id)
    if employee:
        print("Employee found!")
        employee.display()
    else:
        print("Employee not found.")

def update_employee():
    emp_id = input("Enter employee ID: ").strip()

    employee = repo.find(emp_id)
    if not employee:
        print("Employee not found.")
        return

    print("\nCurrent Employee Details:")
    employee.display()
    while True:
        try:
            department = validate_required(
                input("Enter new department: ")
            )
            break
        except ValueError as e:
            print(e)

    while True:
        try:
            salary = validate_salary(
                input("Enter new salary: ")
            )
            break
        except ValueError as e:
            print(e)

    if repo.update(emp_id, department, salary):
        print("Employee updated successfully!")
    else:
        print("Employee not found.")
def remove_employee():
    emp_id = input("Enter employee ID:").strip()

    if repo.remove(emp_id):
        print("Employee removed successfully!")
    else:
        print("Employee not found.")

def total_employees():
    count = repo.count()
    print("Total employees:", count)

if __name__ == "__main__":
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add employee")
        print("2. View all employees")
        print("3. Search employee")
        print("4. Remove employee")
        print("5. Display total employee count")
        print("6. Update employee")
        print("7. Exit")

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
            update_employee()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

    repo.close()