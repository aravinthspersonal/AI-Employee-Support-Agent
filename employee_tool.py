import sqlite3


def get_employee(employee_id):
    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    )

    employee = cursor.fetchone()

    connection.close()

    return employee


