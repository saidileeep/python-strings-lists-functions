import sqlite3
from employee import Employee
class EmployeeRepository:
    def __init__(self,db_name = "employees.db"):
        self.conn = sqlite3.connect(db_name)

        self.conn.execute ("""
            CREATE TABLE IF NOT EXISTS employees (
                id TEXT PRIMARY KEY,
                name TEXT,
                department TEXT,
                salary REAL
                )
                """)
        self.conn.commit()
    def add(self, employee):
        try:
            self.conn.execute("""
            INSERT INTO employees VALUES(?,?,?,?)
            """,employee.to_tuple())
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_all(self):
        cursor = self.conn.execute("SELECT * FROM employees")
        records = cursor.fetchall()
        employees =[]
        for record in records:
            employee = Employee(record[0],record[1],record[2],record[3])
            employees.append(employee)
        return employees


    def find(self, emp_id):
        cursor =  self.conn.execute("SELECT * FROM employees WHERE id = ?", (emp_id,))
        records = cursor.fetchone()
        if records is None:
            return None
        return Employee(records[0], records[1], records[2], records[3])

    def update(self,emp_id,department,salary):
        cursor = self.conn.execute(""" UPDATE employees SET department = ?, salary = ? WHERE id = ?""",(department,salary,emp_id))
        self.conn.commit()
        return cursor.rowcount > 0

    def remove(self, emp_id):
        cursor = self.conn.execute("DELETE FROM employees WHERE id = ?",(emp_id,))
        self.conn.commit()
        return cursor.rowcount > 0

    def count(self):
        cursor = self.conn.execute("SELECT COUNT(*) FROM employees")
        records = cursor.fetchone()
        return records[0]

    def close(self):
        self.conn.close()