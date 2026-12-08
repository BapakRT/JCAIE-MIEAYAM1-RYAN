"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below

expense_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

#strip kalau ada spasi ga sengaja, dihapus
category = input("Enter expense category: ").strip()

#untuk lower case semua input
validasi_lower = [c.lower() for c in expense_categories]

if category.lower() in validasi_lower:
    print("Category accepted.")
else:
    print("Invalid category!")

