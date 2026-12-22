# Employee Management System - Testing

The following test cases were performed to check the application.

## Basic Application Testing

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
|---|---|---|---|
| 1 | Add multiple employees | Employees should be added successfully. | Passed |
| 2 | Add duplicate employee | Display "Employee already exists." | Passed |
| 3 | Add empty employee name | Display "Employee name cannot be empty." | Passed |
| 4 | Search existing employee | Display "Employee found." | Passed |
| 5 | Search nonexistent employee | Display "Employee not found." | Passed |
| 6 | Remove employee | Employee should be removed successfully. | Passed |
| 7 | Display employee count | Display the correct employee count. | Passed |
| 8 | Enter invalid menu option | Display an invalid choice message. | Passed |
| 9 | Exit application | Program should stop running. | Passed |

## Conclusion

All 9 basic test scenarios were executed successfully.
The Employee Management System works as expected.

## JSON Data Persistence Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Add three employees | All three employees are saved | Passed |
| Close and restart application | All three records are loaded | Passed |
| Remove employee ID 102 | Kiran is removed and changes are saved | Passed |
| Restart application again | Only Ravi and Suresh are displayed | Passed |

**Result:** All JSON data persistence tests passed successfully.

## Unit Tests

Command executed:

`python -m unittest -v`

Actual output:

```text
test_id_exists_false (test_employee_manager.TestEmployeeValidation) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s
OK
```

## Day 5 Manual Tests

The following manual scenarios must be tested in the application.

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Enter salary abc | Display an invalid salary message and reject the input. | Pending manual test |
| 2 | Enter salary -5000 | Display a message indicating salary cannot be negative. | Pending manual test |
| 3 | Enter salary 25000 | Accept the valid salary. | Pending manual test |
| 4 | Enter empty employee ID | Display a required-field validation message. | Pending manual test |
| 5 | Enter duplicate employee ID | Display a duplicate ID error message. | Pending manual test |
| 6 | Start application with missing JSON file | Handle the missing file without crashing. | Pending manual test |
| 7 | Start application with invalid JSON file | Handle invalid JSON data without crashing. | Pending manual test |
| 8 | Restart application after saving employee records | Previously saved employee records should load successfully. | Pending manual test |

## Final Result

The basic application tests, JSON persistence tests and unit tests were completed successfully. Day 5 manual tests need to be executed and their actual results recorded.
