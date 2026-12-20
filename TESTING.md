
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