import json
import os
from models.tracker import ExpenseTracker


class JsonHandler:
    FILE_PATH = "data/expenses.json"

    @staticmethod
    def save(tracker: ExpenseTracker):
        os.makedirs("data", exist_ok=True)
        with open(JsonHandler.FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(tracker.to_dict(), f, ensure_ascii=False, indent=2)

    @staticmethod
    def load() -> ExpenseTracker:
        if not os.path.exists(JsonHandler.FILE_PATH):
            return ExpenseTracker()
        try:
            with open(JsonHandler.FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            return ExpenseTracker.from_dict(data)
        except:
            return ExpenseTracker()