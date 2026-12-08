"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below
expense = []

#looping terus sampai 5 kali
for i in range(5):
    print(f"Expense {i + 1}")
    #tetep dijagain pake strip buat hapus spasi yang ga perlu
    category = input("Category: ").strip()
    #biar amount selau Int
    amount = int(input("Amount: "))

    expense.append({
        "Category": category,
        "Amount": amount
    })

print(expense)