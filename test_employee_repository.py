import unittest
from employee import Employee
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):
        def setUp(self):
            self.repo = EmployeeRepository(":memory:")

        def tearDown(self):
            self.repo.close()
        def test_add_and_find(self):
            employee = Employee("101", "Nani", "IT", 25000)
            self.repo.add(employee)
            result = self.repo.find("101")
            self.assertEqual(result.name,"Nani")
            self.assertEqual(result.department,"IT")
            self.assertEqual(result.salary,25000)

        def test_duplicate_id(self):
            employee = Employee("101", "Nani", "IT", 25000)
            self.assertTrue(self.repo.add(employee))
            self.assertFalse(self.repo.add(employee))

        def test_get_all(self):
            employee1 = Employee("101", "Nani", "IT", 25000)
            employee2 = Employee("102", "Ravi", "HR", 30000)

            self.repo.add(employee1)
            self.repo.add(employee2)

            records = self.repo.get_all()

            self.assertEqual(len(records), 2)

            for employee in records:
                self.assertIsInstance(employee, Employee)

        def test_update_employee(self):
            employee = Employee("101", "Nani", "IT", 25000)
            self.repo.add(employee)

            self.assertTrue(self.repo.update("101", "HR", 35000))

            result = self.repo.find("101")

            self.assertEqual(result.department, "HR")
            self.assertEqual(result.salary, 35000)

        def test_remove_nonexistent(self):
            self.assertFalse(self.repo.remove("999"))

        def test_remove_and_count(self):
            employee1 = Employee("101", "Nani", "IT", 25000)
            employee2 = Employee("102", "Ravi", "HR", 30000)

            self.repo.add(employee1)
            self.repo.add(employee2)

            self.assertTrue(self.repo.remove("101"))
            self.assertEqual(self.repo.count(), 1)

if __name__ == "__main__":
    unittest.main()