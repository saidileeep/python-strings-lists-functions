class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print("ID:", self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary:",self.salary)

    def to_tuple(self):
        return(self.emp_id,self.name,self.department,self.salary)
