from datetime import datetime
from abc import ABC, abstractmethod


class Expense(ABC):
    def __init__(self, amount: float, category: str, date: str = None):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.amount = amount
        self.category = category
        self.date = date or datetime.now().isoformat()
    
    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "expense_type": self.__class__.__name__
        }

    @staticmethod
    def from_dict(data: dict):
        exp_type = data.get("expense_type", "RegularExpense")
        if exp_type == "RecurringExpense":
            return RecurringExpense(
                data["amount"], 
                data["category"], 
                data["date"],
                data.get("frequency", "monthly")
            )
        return RegularExpense(data["amount"], data["category"], data["date"])


class RegularExpense(Expense):
    def __str__(self):
        dt = datetime.fromisoformat(self.date)
        return f"💸 {dt.strftime('%Y-%m-%d')} | {self.category:15} | {self.amount:8.2f} ₽"


class RecurringExpense(Expense):
    def __init__(self, amount: float, category: str, date: str = None, frequency: str = "monthly"):
        super().__init__(amount, category, date)
        self.frequency = frequency

    def to_dict(self):
        data = super().to_dict()
        data["frequency"] = self.frequency
        return data

    def __str__(self):
        return f"🔄 {self.frequency.capitalize():8} | {self.category:15} | {self.amount:8.2f} ₽"