from fastapi import FastAPI
from employee_repository import EmployeeRepository

app = FastAPI()
@app.get("/hello")
def hello():
    return {"message": "Employee API is running"}
@app.get("/employees")
def get_employees():
    repo = EmployeeRepository()

    employees = repo.get_all()

    result = []

    for employee in employees:
        result.append({
            "id": employee.emp_id,
            "name": employee.name,
            "department": employee.department,
            "salary": employee.salary
        })

    repo.close()

    return result