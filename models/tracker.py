from collections import defaultdict
from datetime import datetime
from models.expense import Expense, RegularExpense, RecurringExpense
import matplotlib.pyplot as plt


class ExpenseTracker:
    def __init__(self):
        self.expenses = []  # список всех расходов

    def add_expense(self, expense: Expense):
        self.expenses.append(expense)

    def get_all(self):
        return self.expenses

    def delete_expense(self, index: int) -> bool:
        if 0 <= index < len(self.expenses):
            del self.expenses[index]
            return True
        return False

    def filter_by_category(self, category: str):
        return [e for e in self.expenses if e.category.lower() == category.lower()]

    def filter_by_period(self, start_date: str, end_date: str):
        start = datetime.fromisoformat(start_date)
        end = datetime.fromisoformat(end_date)
        result = []
        for e in self.expenses:
            dt = datetime.fromisoformat(e.date)
            if start <= dt <= end:
                result.append(e)
        return result

    def total_by_period(self, start_date: str, end_date: str) -> float:
        return sum(e.amount for e in self.filter_by_period(start_date, end_date))

    def total_by_category(self):
        total = defaultdict(float)
        for e in self.expenses:
            total[e.category] += e.amount
        return dict(total)

    def show_pie_chart(self):
        if not self.expenses:
            print("Нет данных для графика!")
            return
        
        totals = self.total_by_category()
        categories = list(totals.keys())
        amounts = list(totals.values())

        plt.figure(figsize=(8, 6))
        plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=90)
        plt.title('Расходы по категориям')
        plt.axis('equal')
        plt.show()

    def to_dict(self):
        return {"expenses": [e.to_dict() for e in self.expenses]}

    @staticmethod
    def from_dict(data: dict):
        tracker = ExpenseTracker()
        for exp_data in data.get("expenses", []):
            tracker.add_expense(Expense.from_dict(exp_data))
        return tracker