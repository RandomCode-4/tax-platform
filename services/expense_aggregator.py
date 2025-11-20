from models.expense import Expense

class ExpenseAggregator:
    def __init__(self):
        self.expenses = []

    def add_expense(self, description, category, value_net):
        exp = Expense(description, category, value_net)
        self.expenses.append(exp)
        return exp

    def total_by_category(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.value_net
        return totals

    def total_expenses(self):
        return sum(e.value_net for e in self.expenses)
