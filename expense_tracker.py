
import csv
from datetime import datetime

# Function to check the date
def check_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# Function to check the amount
def check_amount(amount):
    try:
        return float(amount) > 0
    except ValueError:
        return False


# Function to calculate category totals
def calculate_totals(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    return totals


# Function to save expenses in CSV
def save_expenses(expenses):
    with open("expenses.csv", "w", newline="") as file:
        fields = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(expenses)


# Main program
expenses = []

while True:
    date = input("Enter date (YYYY-MM-DD): ")

    if not check_date(date):
        print("Invalid date! Try again.")
        continue

    category = input("Enter category: ")

    if category.strip() == "":
        print("Category cannot be empty!")
        continue

    amount = input("Enter amount: ")

    if not check_amount(amount):
        print("Invalid amount! Enter a positive number.")
        continue

    expense = {
        "date": date,
        "category": category,
        "amount": float(amount)
    }

    expenses.append(expense)

    choice = input("Add another expense? (yes/no): ")

    if choice.lower() != "yes":
        break


# Display category totals
print("\n--- Expense Summary ---")

totals = calculate_totals(expenses)

for category, total in totals.items():
    print(category, ":", total)

# Save expenses
save_expenses(expenses)

print("\nExpenses saved successfully in expenses.csv")
