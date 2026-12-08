"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


highest = max(expenses, key=lambda expense: expense["amount"])
#lambda kasih tahu max untuk membandingkan berdasarkan amount

print("Highest Expense")
print()
print(f"Category : {highest['category']}")
print(f"Amount   : {highest['amount']}")