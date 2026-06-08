from fastmcp import FastMCP
import requests

mcp = FastMCP("Expense Tracker")

BASE_URL = "https://fastapi-expense-tracker-mn6w.onrender.com"


@mcp.tool
def list_expenses():
    """List all expenses."""
    response = requests.get(f"{BASE_URL}/expenses")
    response.raise_for_status()
    return response.json()


@mcp.tool
def add_expense(
    amount: float,
    category: str,
    description: str,
    expense_date: str,
):
    """Add a new expense."""

    payload = {
        "amount": amount,
        "category": category,
        "description": description,
        "expense_date": expense_date,
    }

    response = requests.post(
        f"{BASE_URL}/expenses",
        json=payload,
    )

    response.raise_for_status()
    return response.json()


@mcp.tool
def get_expenses_by_date_range(
    start_date: str,
    end_date: str,
):
    """Get expenses between two dates."""

    response = requests.get(
        f"{BASE_URL}/expenses/range",
        params={
            "start_date": start_date,
            "end_date": end_date,
        },
    )

    response.raise_for_status()
    return response.json()


@mcp.tool
def delete_expense(expense_id: int):
    """Delete an expense by ID."""

    response = requests.delete(
        f"{BASE_URL}/expenses/{expense_id}"
    )

    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    mcp.run()