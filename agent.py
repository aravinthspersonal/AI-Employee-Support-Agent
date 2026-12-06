import re

from employee_tool import get_employee
from rag import ask_rag


def choose_tool(question):

    question_lower = question.lower()

    # Questions about a specific employee
    if re.search(r"\bemployee\s+\d+\b", question_lower):
        return "DATABASE"

    # Questions asking about employee details
    if any(word in question_lower for word in [
        "leave balance",
        "department",
        "employee name",
        "employee details"
    ]):
        return "DATABASE"

    # Everything else goes to the company-policy RAG system
    return "RAG"


def agent(question):

    tool = choose_tool(question)

    if tool == "DATABASE":

        match = re.search(r"\d+", question)

        if not match:
            return "Please provide a valid employee ID."

        employee_id = int(match.group())

        employee = get_employee(employee_id)

        if employee is None:
            return f"Employee {employee_id} was not found."

        employee_id, name, department, leave_balance = employee

        return (
            f"Employee {name} (ID: {employee_id}) "
            f"works in {department} and has "
            f"{leave_balance} days of leave remaining."
        )

    elif tool == "RAG":

        return ask_rag(question)

    else:

        return "I could not determine how to handle your question."


# Test (only runs when you execute: python agent.py)
if __name__ == "__main__":
    print(agent("How many days can employees work from home?"))