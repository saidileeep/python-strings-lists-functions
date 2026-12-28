import sqlite3
from employee_manager import validate_required, validate_salary

conn = sqlite3.connect("employees.db")


def create_table():
    conn.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id TEXT PRIMARY KEY,
        name TEXT,
        department TEXT,
        salary REAL
    )
    """)
    conn.commit()


def add_employee():

    # Employee ID validation
    while True:
        try:
            emp_id = validate_required(input("Enter employee ID: "))

            cursor = conn.execute(
                "SELECT 1 FROM employees WHERE id = ?", (emp_id,)
            )

            if cursor.fetchone():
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

    try:
        conn.execute("""
        INSERT INTO employees (id, name, department, salary)
        VALUES (?, ?, ?, ?)
        """, (emp_id, name, department, salary))

        conn.commit()
        print("Employee added successfully!")

    except sqlite3.IntegrityError:
        print("Employee ID already exists!")

def view_employees():
    cursor = conn.execute("SELECT * FROM employees")
    records = cursor.fetchall()

    if not records:
        print("No employees found.")
    else:
        for employee in records:
            print("ID:", employee[0])
            print("Name:", employee[1])
            print("Department:", employee[2])
            print("Salary:", employee[3])
            print("--------------------")


def search_employee():
    emp_id = input("Enter employee ID: ").strip()

    cursor = conn.execute(
        "SELECT * FROM employees WHERE id = ?", (emp_id,)
    )

    employee = cursor.fetchone()

    if employee:
        print("Employee found!")
        print("ID:", employee[0])
        print("Name:", employee[1])
        print("Department:", employee[2])
        print("Salary:", employee[3])
    else:
        print("Employee not found.")

def update_employee():
    emp_id = input("Enter employee ID: ").strip()

    cursor = conn.execute(
        "SELECT * FROM employees WHERE id = ?", (emp_id,)
    )

    employee = cursor.fetchone()

    if not employee:
        print("Employee not found.")
        return

    print("\nCurrent Employee Details:")
    print("ID:", employee[0])
    print("Name:", employee[1])
    print("Department:", employee[2])
    print("Salary:", employee[3])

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

    conn.execute("""
    UPDATE employees SET department = ?, salary = ?
    WHERE id = ?
    """, (department, salary, emp_id))

    conn.commit()

    print("Employee updated successfully!")

def remove_employee():
    emp_id = input("Enter employee ID:").strip()
    cursor= conn.execute(
        "DELETE FROM employees WHERE id =?",(emp_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        print("Employee not found.")
    else:
        print("Employee removed successfully!")

def total_employees():
    cursor = conn.execute("SELECT COUNT(*) FROM employees")
    count = cursor.fetchone()[0]

    print("Total employees:", count)


if __name__ == "__main__":
    create_table()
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

    conn.close()