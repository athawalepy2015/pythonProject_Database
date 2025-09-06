import sqlite3

# Connect to the SQLite database (create if not exists)
conn = sqlite3.connect('payroll_system.db')
cursor = conn.cursor()

# Task 1: Database Schema Design
# Create tables
cursor.execute('''CREATE TABLE IF NOT EXISTS Employee (
                    employee_id INTEGER PRIMARY KEY,
                    name TEXT,
                    address TEXT,
                    salary REAL
                )''')

cursor.execute('''CREATE TABLE IF NOT EXISTS Payroll (
                    payroll_id INTEGER PRIMARY KEY,
                    employee_id INTEGER,
                    salary REAL,
                    bonus REAL,
                    deductions REAL,
                    FOREIGN KEY (employee_id) REFERENCES Employee(employee_id)
                )''')

# Task 2: Data Population
# Insert sample data
cursor.execute('''INSERT INTO Employee (name, address, salary) VALUES 
                ('John Doe', '123 Main St, Cityville', 50000.00),
                ('Jane Smith', '456 Elm St, Townsville', 60000.00),
                ('Michael Johnson', '789 Oak St, Villagetown', 70000.00)
                ''')

cursor.execute('''INSERT INTO Payroll (employee_id, salary, bonus, deductions) VALUES 
                (1, 50000.00, 2000.00, 1000.00),
                (2, 60000.00, 2500.00, 1200.00),
                (3, 70000.00, 3000.00, 1500.00)
                ''')

# Task 3: Querying the Database
# Retrieve all employees
cursor.execute('''SELECT * FROM Employee''')
print("All Employees:")
print(cursor.fetchall())

# Retrieve details of a specific employee
cursor.execute('''SELECT * FROM Employee WHERE employee_id = ?''', (2,))
print("\nDetails of Employee with ID 2:")
print(cursor.fetchone())

# Calculate total salary paid in a specific time period
cursor.execute('''SELECT SUM(salary + bonus - deductions) AS total_salary FROM Payroll''')
print("\nTotal Salary Paid:")
print(cursor.fetchone()[0])

# Calculate the average salary of all employees
cursor.execute('''SELECT AVG(salary) AS average_salary FROM Employee''')
print("\nAverage Salary:")
print(cursor.fetchone()[0])

# Find the employee with the highest salary
cursor.execute('''SELECT * FROM Employee ORDER BY salary DESC LIMIT 1''')
print("\nEmployee with Highest Salary:")
print(cursor.fetchone())

# Find the employee with the lowest salary
cursor.execute('''SELECT * FROM Employee ORDER BY salary ASC LIMIT 1''')
print("\nEmployee with Lowest Salary:")
print(cursor.fetchone())

# Task 5: Updating and Deleting Data
# Update employee information
cursor.execute('''UPDATE Employee SET address = ? WHERE employee_id = ?''', ('789 Maple St, Countryside', 3))
conn.commit()
print("\nEmployee information updated.")

# Delete an employee
cursor.execute('''DELETE FROM Employee WHERE employee_id = ?''', (1,))
conn.commit()
print("Employee deleted.")

# Task 6: Advanced Queries (Optional)
# Retrieve employees earning above a certain threshold
cursor.execute('''SELECT * FROM Employee WHERE salary > ?''', (55000,))
print("\nEmployees Earning Above $55,000:")
print(cursor.fetchall())

#Calculate total expenses on salaries for a particular department (assuming department_id is added to Employee table)
cursor.execute('''SELECT SUM(salary) FROM Employee WHERE department_id = ?''', (1,))
print("\nTotal Expenses on Salaries for Department 1:")
print(cursor.fetchone()[0])

# Close the connection
conn.close()
