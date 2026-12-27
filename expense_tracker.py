"""A small command-line expense tracker. Uses only the Python standard library."""

import csv
import math
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "amount", "note"]


def load_expenses():
    """Return all saved expenses as a list of dictionaries."""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expense(category, amount, note):
    """Add one expense to the CSV file, writing the header the first time."""
    is_new = not DATA_FILE.exists()
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({
            "date": date.today().isoformat(),
            "category": category,
            "amount": f"{amount:.2f}",
            "note": note,
        })


def ask_amount():
    """Keep asking until the user types a positive number."""
    while True:
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Please type a number, such as 120 or 45.50")
            continue
        if math.isfinite(amount) and amount > 0:
            return amount
        print("The amount must be more than zero.")


def add_expense():
    category = input("Category (food, travel...): ").strip().lower() or "other"
    amount = ask_amount()
    note = input("Note (optional): ").strip()
    save_expense(category, amount, note)
    print("Saved.")


def show_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses yet.")
        return
    for item in expenses:
        print(f"{item['date']}  {item['category']:<12} {float(item['amount']):>10.2f}  {item['note']}")


def show_summary():
    """Print the total spent in each category."""
    totals = {}
    for item in load_expenses():
        totals[item["category"]] = totals.get(item["category"], 0) + float(item["amount"])
    if not totals:
        print("No expenses yet.")
        return
    for category, total in sorted(totals.items(), key=lambda pair: pair[1], reverse=True):
        print(f"{category:<12} {total:>10.2f}")
    print(f"{'TOTAL':<12} {sum(totals.values()):>10.2f}")


def main():
    actions = {"1": add_expense, "2": show_expenses, "3": show_summary}
    while True:
        print("\n1) Add  2) List  3) Summary  4) Quit")
        choice = input("Choose: ").strip()
        if choice == "4":
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Please choose 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
