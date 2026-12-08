"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""



# Write your solution below
expenses = [
    {"Category": "Food and Beverage", "Amount": 50000},
    {"Category": "Transportation", "Amount": 20000},
    {"Category": "Entertainment", "Amount": 100000},
]

import pandas as pd

df = pd.DataFrame(expenses)
df.index = df.index + 1      # Biar startnya dari 1 bukan 0
df.index.name = "No"
print(df)


    