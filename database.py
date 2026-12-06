import sqlite3

connection = sqlite3.connect("company.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    leave_balance INTEGER
)
""")

print("Employees table created")

cursor.execute("""
INSERT OR IGNORE INTO employees
(id, name, department, leave_balance)
VALUES
(101, 'Arun', 'IT', 8)
""")

cursor.execute("""
INSERT OR IGNORE INTO employees
(id, name, department, leave_balance)
VALUES
(102, 'Priya', 'HR', 5)
""")

cursor.execute("""
INSERT OR IGNORE INTO employees
(id, name, department, leave_balance)
VALUES
(103, 'Ravi', 'Finance', 10)
""")

connection.commit()

cursor.execute("SELECT * FROM employees")

employees = cursor.fetchall()

print(employees)

connection.close()