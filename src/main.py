import uuid
from typing import List, Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

app = FastAPI(title="Smart Expense Tracker API")

# In-memory database storage
expenses_db = []


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Expense description")
    amount: float = Field(..., gt=0, description="Amount spent, must be greater than 0")
    category: str = Field(..., min_length=1, description="Expense category")
    date: str = Field(..., description="ISO formatted date string e.g., YYYY-MM-DD")


class Expense(ExpenseCreate):
    id: str


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense: ExpenseCreate):
    """Add a new expense."""
    new_expense = Expense(id=str(uuid.uuid4()), **expense.model_dump())
    expenses_db.append(new_expense)
    return new_expense


@app.get("/expenses", response_model=List[Expense])
def get_expenses(category: Optional[str] = Query(None, description="Filter expenses by category")):
    """View all expenses or filter by category."""
    if category:
        return [e for e in expenses_db if e.category.lower() == category.lower()]
    return expenses_db


@app.get("/expenses/total")
def get_total_expenses(category: Optional[str] = Query(None, description="Category to sum total for")):
    """Calculate total expenses overall or by category."""
    if category:
        filtered = [e for e in expenses_db if e.category.lower() == category.lower()]
        total = sum(e.amount for e in filtered)
        return {"category": category, "total": total, "count": len(filtered)}

    total = sum(e.amount for e in expenses_db)
    return {"category": "all", "total": total, "count": len(expenses_db)}


@app.delete("/expenses/{expense_id}", status_code=200)
def delete_expense(expense_id: str):
    """Delete an expense by ID."""
    for idx, expense in enumerate(expenses_db):
        if expense.id == expense_id:
            deleted_expense = expenses_db.pop(idx)
            return {"message": "Expense deleted successfully", "deleted_id": deleted_expense.id}
    raise HTTPException(status_code=404, detail="Expense not found")
