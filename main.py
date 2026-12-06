import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import agent

app = FastAPI(title="AI Employee Support Agent")


class Employee(BaseModel):
    id: int
    name: str
    department: str
    leave_balance: int


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "AI Employee Support Agent is running"
    }


@app.get("/employee")
def get_employee():
    return {
        "id": 101,
        "name": "Arun",
        "department": "IT",
        "leave_balance": 8
    }


@app.get("/employees")
def get_all_employees():

    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    connection.close()

    return {
        "employees": employees
    }


@app.get("/employees/{employee_id}")
def get_employee_by_id(employee_id: int):

    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    )

    employee = cursor.fetchone()

    connection.close()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {
        "employee": employee
    }


@app.post("/employees")
def create_employee(employee: Employee):

    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO employees (id, name, department, leave_balance)
            VALUES (?, ?, ?, ?)
            """,
            (
                employee.id,
                employee.name,
                employee.department,
                employee.leave_balance
            )
        )
        connection.commit()

    except sqlite3.IntegrityError:
        connection.close()
        raise HTTPException(status_code=409, detail="Employee ID already exists")

    connection.close()

    return {
        "message": "Employee created successfully",
        "employee": employee
    }


@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, employee: Employee):

    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE employees
        SET name = ?, department = ?, leave_balance = ?
        WHERE id = ?
        """,
        (
            employee.name,
            employee.department,
            employee.leave_balance,
            employee_id
        )
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(status_code=404, detail="Employee not found")

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    )

    updated_employee = cursor.fetchone()

    connection.close()

    return {
        "message": "Employee updated successfully",
        "employee": updated_employee
    }


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    connection = sqlite3.connect("company.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id = ?",
        (employee_id,)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(status_code=404, detail="Employee not found")

    connection.close()

    return {
        "message": "Employee deleted successfully"
    }


@app.post("/ask")
def ask_question(data: Question):
    answer = agent(data.question)

    return {
        "question": data.question,
        "answer": answer
    }


