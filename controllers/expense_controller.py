from datetime import datetime
from models.tracker import ExpenseTracker
from models.expense import RegularExpense, RecurringExpense
from utils.json_handler import JsonHandler
from views.console_view import ConsoleView


class ExpenseController:
    def __init__(self):
        self.tracker = JsonHandler.load()
        self.view = ConsoleView()

    def run(self):
        while True:
            choice = self.view.show_menu()
            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.show_all()
            elif choice == "3":
                self.delete_expense()
            elif choice == "4":
                self.filter_category()
            elif choice == "5":
                self.filter_period()
            elif choice == "6":
                self.total_period()
            elif choice == "7":
                self.tracker.show_pie_chart()
            elif choice == "8":
                JsonHandler.save(self.tracker)
                print("💾 Saved successfully!")
            elif choice == "9":
                self.tracker = JsonHandler.load()
                print("📂 Loaded from JSON!")
            elif choice == "0":
                JsonHandler.save(self.tracker)
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid option!")

    def add_expense(self):
        try:
            amount = float(input("Amount: "))
            category = input("Category (food/transport/entertainment/etc): ").strip()
            exp_type = input("Type (regular/recurring): ").lower()

            if exp_type == "recurring":
                frequency = input("Frequency (monthly/weekly/yearly): ") or "monthly"
                expense = RecurringExpense(amount, category, frequency=frequency)
            else:
                expense = RegularExpense(amount, category)

            self.tracker.add_expense(expense)
            print("✅ Expense added!")
        except ValueError as e:
            print(f"❌ Error: {e}")

    def show_all(self):
        expenses = self.tracker.get_all()
        if not expenses:
            print("No expenses yet.")
            return
        for i, exp in enumerate(expenses):
            print(f"{i:2}. {exp}")

    def delete_expense(self):
        self.show_all()
        try:
            idx = int(input("Enter index to delete: "))
            if self.tracker.delete_expense(idx):
                print("🗑️ Deleted!")
            else:
                print("❌ Invalid index!")
        except:
            print("❌ Invalid input!")

    def filter_category(self):
        cat = input("Category: ")
        filtered = self.tracker.filter_by_category(cat)
        for e in filtered:
            print(e)
        print(f"Total: {sum(e.amount for e in filtered):.2f} ₽")

    def filter_period(self):
        start = input("Start date (YYYY-MM-DD): ")
        end = input("End date (YYYY-MM-DD): ")
        filtered = self.tracker.filter_by_period(start + "T00:00:00", end + "T23:59:59")
        for e in filtered:
            print(e)

    def total_period(self):
        start = input("Start date (YYYY-MM-DD): ")
        end = input("End date (YYYY-MM-DD): ")
        total = self.tracker.total_by_period(start + "T00:00:00", end + "T23:59:59")
        print(f"Total expenses from {start} to {end}: {total:.2f} ₽")