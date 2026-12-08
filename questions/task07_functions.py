"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""
import pandas as pd
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

#solusi task 3
def show_expenses(expenses):
    df = pd.DataFrame(expenses)
    df.index = df.index + 1      # Biar startnya dari 1 bukan 0
    df.index.name = "No"
    print(df)

#solusi task 4
def calculate_total(expenses):
    return sum(expense["amount"] for expense in expenses)

#solusi task 5
def highest_expense(expenses):
    return max(expenses, key=lambda expense: expense["amount"])
    # lambda kasih tahu max untuk membandingkan berdasarkan amount


show_expenses(expenses)

print()
total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")

print()
highest = highest_expense(expenses)
print("Highest Expense")
print()
print(f"Category : {highest['category']}")
print(f"Amount   : Rp {highest['amount']}")