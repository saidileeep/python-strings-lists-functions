
import unittest
from employee_manager import validate_required, validate_salary, id_exists


class TestEmployeeValidation(unittest.TestCase):

    # Test validate_salary()

    def test_validate_salary_valid(self):
        self.assertEqual(validate_salary("25000"), 25000.0)

    def test_validate_salary_invalid(self):
        with self.assertRaises(ValueError):
            validate_salary("abc")

    def test_validate_salary_negative(self):
        with self.assertRaises(ValueError):
            validate_salary("-5000")

    def test_validate_salary_zero(self):
        self.assertEqual(validate_salary("0"), 0.0)

    # Test validate_required()

    def test_validate_required_valid(self):
        self.assertEqual(validate_required("  Ravi  "), "Ravi")

    def test_validate_required_empty(self):
        with self.assertRaises(ValueError):
            validate_required("   ")

    # Test id_exists()

    def test_id_exists_true(self):
        employees = [{"id": "101", "name": "Ravi"}]
        self.assertTrue(id_exists(employees, "101"))

    def test_id_exists_false(self):
        employees = [{"id": "101", "name": "Ravi"}]
        self.assertFalse(id_exists(employees, "999"))


if __name__ == "__main__":
    unittest.main()
