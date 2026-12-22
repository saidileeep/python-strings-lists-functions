
# Employee Management System - Testing

The following test cases were performed to check the application.

| Test No. | Test Scenario | Expected Result | Actual Result |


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

All 9 test scenarios were executed successfully.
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

## Day 5 – Manual Testing Results

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Add employee | Employee should be added successfully. | Passed |
| 2 | View all employees | All employee records should be displayed. | Passed – 3 employees displayed |
| 3 | Search existing employee | Employee details should be displayed. | Passed – Employee found |
| 4 | Search non-existing employee | Display "Employee not found." | Passed |
| 5 | Remove employee | Employee should be removed successfully. | Passed |
| 6 | Display employee count | Display the correct employee count. | Passed – 2 employees |
| 7 | Enter invalid menu option | Display "Invalid option." | Passed |
| 8 | Exit application | Display goodbye message and exit. | Passed – Goodbye message displayed |