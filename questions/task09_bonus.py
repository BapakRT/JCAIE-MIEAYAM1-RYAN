"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""


import os
import pandas as pd

VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]


def add_expense(expenses):
    category = input("Category: ").strip()

    matched = ""
    for valid in VALID_CATEGORIES:
        if category.lower() == valid.lower():
            matched = valid

    if matched == "":
        print("Invalid category!")
        return

    amount = input("Amount: ").strip()
    if not amount.isdigit():
        print("Invalid amount!")
        return

    expenses.append({"category": matched, "amount": int(amount)})
    print()
    print("Expense added successfully!")


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    df = pd.DataFrame(expenses)
    df.index = df.index + 1      # Biar startnya dari 1 bukan 0
    df.index.name = "No"
    print(df)


def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)


def search_expense(expenses):
    search = input("Enter category: ").strip()

    found = False
    for expense in expenses:
        if expense["category"].lower() == search.lower():
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    if not found:
        print("Expense not found.")


def save_expenses(expenses):
    os.makedirs("data", exist_ok=True)

    file = open("data/expenses.txt", "w")
    for expense in expenses:
        file.write(f"{expense['category']},{expense['amount']}\n")
    file.close()

    print("Expenses successfully saved.")


expenses = []

while True:
    print()
    print("========== Expense Tracker ==========")
    print()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit")
    print()
    choice = input("Choose: ").strip()
    print()

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        show_expenses(expenses)
    elif choice == "3":
        print(f"Total Expense: Rp{calculate_total(expenses)}")
    elif choice == "4":
        search_expense(expenses)
    elif choice == "5":
        save_expenses(expenses)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")