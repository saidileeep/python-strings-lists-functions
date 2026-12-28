import unittest
from employee import Employee
class TestEmployee(unittest.TestCase):

    def test_attributes(self):
        emp = Employee("101", "Nani", "IT", 25000)

        self.assertEqual(emp.emp_id, "101")
        self.assertEqual(emp.name, "Nani")
        self.assertEqual(emp.department, "IT")
        self.assertEqual(emp.salary, 25000)
    def test_to_tuple(self):
        emp = Employee("102", "Ravi", "HR", 30000)

        self.assertEqual(
            emp.to_tuple(),
            ("102", "Ravi", "HR", 30000)
        )

    def test_independent_objects(self):
        emp1 = Employee("101", "Nani", "IT", 25000)
        emp2 = Employee("102", "Ravi", "HR", 30000)

        emp1.salary = 40000

        self.assertEqual(emp1.salary, 40000)
        self.assertEqual(emp2.salary, 30000)