"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


import os
#untuk library python flder, file dan path

os.makedirs("data", exist_ok=True)
#karena ga ada path folder, pake make dirs untuk make directories
#pathnya = data/expenses.txt
#check, kalau ada dia = true

file = open("data/expenses.txt", "w")

for expense in expenses:
    file.write(f"{expense['category']},{expense['amount']}\n")

file.close()

print("Expenses successfully saved.")