import json
import os
from datetime import date
DATA_FILE = "finance_data.json"

def load_transactions():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_transactions(transactions):
    with open(DATA_FILE, "w") as file:
        json.dump(transactions, file, indent=4)



def get_amount():
    while True:
        text = input("Enter amount: ")
        try:
            amount = float(text)
            if amount > 0:
                return round(amount, 2)
            print("Amount must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")


def get_category():
    while True:
        category = input("Enter category (e.g. Food, Rent, Salary): ").strip().title()
        if category:
            return category
        print("Category cannot be empty.")

def get_date():
    while True:
        text = input("Enter date YYYY-MM-DD (press Enter for today): ").strip()
        if text == "":
            return str(date.today())
        try:
            date.fromisoformat(text)
            return text
        except ValueError:
            print("Wrong format. Example: 2026-12-11")



def add_transaction(transactions, kind):
    print(f"\n--- Add {kind} ---")
    transaction = {
        "type": kind,
        "amount": get_amount(),
        "category": get_category(),
        "description": input("Enter description (optional): ").strip(),
        "date": get_date(),
    }
    transactions.append(transaction)
    save_transactions(transactions)
    print(f"{kind.title()} added successfully!")


def show_transactions(transactions):
    if not transactions:
        print("No transactions found.")
        return
    print(f"\n{'No':<4}{'Date':<12}{'Type':<9}{'Category':<14}{'Amount':>12}  Description")
    print("-" * 70)
    for number, t in enumerate(transactions, start=1):
        print(f"{number:<4}{t['date']:<12}{t['type']:<9}{t['category']:<14}"
              f"{t['amount']:>12,.2f}  {t['description']}")



def filter_by_category(transactions):
    categories = sorted(set(t["category"] for t in transactions))
    if not categories:
        print("No transactions yet.")
        return
    print("\nAvailable categories:", ", ".join(categories))
    choice = input("Enter category to filter: ").strip().title()
    results = [t for t in transactions if t["category"] == choice]
    show_transactions(results)
    if results:
        total = sum(t["amount"] for t in results)
        print(f"\nTotal for {choice}: {total:,.2f}")

def delete_transaction(transactions):
    show_transactions(transactions)
    if not transactions:
        return
    text = input("\nEnter the No of the transaction to delete: ").strip()
    if not text.isdigit() or not 1 <= int(text) <= len(transactions):
        print("Invalid number.")
        return
    removed = transactions.pop(int(text) - 1)
    save_transactions(transactions)
    print(f"Deleted: {removed['category']} {removed['amount']:,.2f}")


def category_totals(transactions, kind):
    totals = {}
    for t in transactions:
        if t["type"] == kind:
            totals[t["category"]] = totals.get(t["category"], 0) + t["amount"]
    return totals



def summary_report(transactions):
    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = total_income - total_expense

    print("\n========== SUMMARY REPORT ==========")
    print(f"Total Income   : {total_income:>12,.2f}")
    print(f"Total Expenses : {total_expense:>12,.2f}")
    print(f"Balance        : {balance:>12,.2f}")
    if total_income > 0:
        print(f"Savings Rate   : {balance / total_income * 100:>11.1f}%")

    for kind in ("income", "expense"):
        totals = category_totals(transactions, kind)
        grand_total = sum(totals.values())
        print(f"\n{kind.title()} by category:")
        if not totals:
            print("  (none)")
        for category, amount in sorted(totals.items(), key=lambda item: -item[1]):
            percent = amount / grand_total * 100
            bar = "#" * int(percent / 5)
            print(f"  {category:<14}{amount:>12,.2f}  {percent:5.1f}%  {bar}")
def show_menu():
    print("\n===== PERSONAL FINANCE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. Filter by Category")
    print("5. Summary Report")
    print("6. Delete Transaction")
    print("7. Exit")


def main():
    transactions = load_transactions()
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            add_transaction(transactions, "income")
        elif choice == "2":
            add_transaction(transactions, "expense")
        elif choice == "3":
            show_transactions(transactions)
        elif choice == "4":
            filter_by_category(transactions)
        elif choice == "5":
            summary_report(transactions)
        elif choice == "6":
            delete_transaction(transactions)
        elif choice == "7":
            print("Goodbye! Your data is saved.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main()
