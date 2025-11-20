from fastapi import APIRouter
from services.expense_aggregator import ExpenseAggregator

router = APIRouter()
aggr = ExpenseAggregator()

@router.post("/add")
def add_expense(data: dict):
    return aggr.add_expense(data["description"], data["category"], data["value_net"])

@router.get("/summary")
def summary():
    return {
        "by_category": aggr.total_by_category(),
        "total": aggr.total_expenses()
    }
