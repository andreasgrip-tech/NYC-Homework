import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation

# File names live in constants so there's one place to change them
EXPENSES_FILE = "expenses.csv"
CATEGORIES_FILE = "categories.csv"

# Used only the first time, to seed categories.csv if it doesn't exist yet
DEFAULT_CATEGORIES = ["Food", "Transport", "Rent", "Entertainment", "Other"]


def init_files():
    # Create categories.csv with defaults on first run after that the user edits it freely
    if not os.path.exists(CATEGORIES_FILE):
        with open(CATEGORIES_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            for category in DEFAULT_CATEGORIES:
                writer.writerow([category])

    # Create expenses.csv with a header row so DictReader can use column names later
    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, "w", newline="") as f:
            csv.writer(f).writerow(["category", "amount", "datetime"])


def load_categories():
    # Re-read the file on every call, so new categories show up without restarting
    with open(CATEGORIES_FILE, newline="") as f:
        # One category per line skip blank lines
        return [row[0].strip() for row in csv.reader(f) if row and row[0].strip()]


def choose_category():
    categories = load_categories()

    # Show a numbered list so the user picks instead of typing (no typos, no duplicates like "food"/"Food")
    for i, category in enumerate(categories, start=1):
        print(f"  {i}. {category}")

    choice = input("Category number: ").strip()

    # Validate: must be a number inside the list's range
    if choice.isdigit() and 1 <= int(choice) <= len(categories):
        return categories[int(choice) - 1]

    print("Invalid category.")
    return None  # Caller treats None as "cancelled"


def read_amount():
    # Keep asking until we get a valid positive number
    while True:
        text = input("Amount: ").strip()
        try:
            # Decimal avoids float rounding errors (0.1 + 0.2 != 0.3 with floats), which matters for money
            amount = Decimal(text)
            if amount > 0:
                return amount
        except InvalidOperation:
            pass  # Not a number, fall through to the error message
        print("Please enter a positive number.")


def add_expense():
    category = choose_category()
    if category is None:
        return  # User picked badly, go back to the menu

    amount = read_amount()

    # Timestamp is generated automatically; ISO-style format sorts correctly as text
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Append mode ("a") adds a row without touching existing data
    with open(EXPENSES_FILE, "a", newline="") as f:
        csv.writer(f).writerow([category, amount, now])

    print("Expense saved.")


def total_expenses(category=None):
    # One function for both totals: category=None means "sum everything"
    total = Decimal("0")
    with open(EXPENSES_FILE, newline="") as f:
        for row in csv.DictReader(f):
            if category is None or row["category"] == category:
                total += Decimal(row["amount"])
    return total


def total_of_category():
    category = choose_category()
    if category is not None:
        print(f"Total for {category}: {total_expenses(category)}")


def main():
    init_files()

    # Loop until the user chooses 0
    while True:
        print("\n1. Add expense")
        print("2. Total expenses of category")
        print("3. Total expenses")
        print("0. EXIT")
        option = input("Choose: ").strip()

        # Dispatch to the right function based on the menu choice
        if option == "1":
            add_expense()
        elif option == "2":
            total_of_category()
        elif option == "3":
            print(f"Total expenses: {total_expenses()}")
        elif option == "0":
            print("Bye!")
            break
        else:
            print("Invalid option.")


# Only run the menu when executed directly, not when imported
if __name__ == "__main__":
    main()