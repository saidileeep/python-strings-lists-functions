1. What is the difference between a list and a dictionary? When would you use each?
2. What does try / except / else / finally do? Give one example from your project.
3. Why did we move from JSON to SQLite? Give one advantage of SQLite.
4. What does if __name__ == "__main__": do, and why did your unit tests need it?
5. Why are ? placeholders safer than putting values directly into SQL?
6. What is the difference between a commit, a Pull Request and a merge on GitHub?

ANSWERS:

1ans: list stores multiple values and uses index to access them list uses [] brackets to store data.
      dictionary stores data in key value pairs and it uses {} brackets.
      we use a list to store multiple employees details and a dictionary stores individual employee details.


2ans: try: try block contains a code that might produce an error
      eg;  try:
              number=int(input("enter a number:"))
      if we enter a hello instead of number it occurs an error

       except: except block runs when an error occurs inside the try block
       else : else block executes only when try block executes successfully
       finally: final block executes whether an error occurs or not

       i used this try and except to handle invalid salary inputs without crashing the program


3ans: json stores data in a file and Sqlite stores data in a database tables in rows and columns
      advantage of SQLite we can easily update,inserting and deleting employee records easily


4ans: it runs the main program only when the python file is executed directly and it helps unit tests import and functions without starting the employee menu

5ans: Placeholders separate user inputs from SQL commands and treat
      the inputs only as data. This helps prevent SQL injection.

      Unsafe example:
      conn.execute(f"SELECT * FROM employees WHERE id = '{emp_id}'")

      Safe example:
      conn.execute("SELECT * FROM employees WHERE id = ?", (emp_id,))


6ans: commit: commit saves changes permanently
      pull request: it request a review of changes into another branch
      merge : combines the one branch into another.