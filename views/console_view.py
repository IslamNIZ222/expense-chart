class ConsoleView:
    @staticmethod
    def show_menu():
        print("\n" + "="*50)
        print("💰 EXPENSE CHART")
        print("="*50)
        print("1. Add expense")
        print("2. Show all expenses")
        print("3. Delete expense")
        print("4. Filter by category")
        print("5. Filter by period")
        print("6. Total by period")
        print("7. Show expenses by category (chart)")
        print("8. Save to JSON")
        print("9. Load from JSON")
        print("0. Exit")
        return input("Choose option: ")