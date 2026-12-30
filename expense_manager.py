
import json
import os


FILE_NAME = "expenses.json"


# Load expenses from JSON file
def load_expenses():

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


# Save expenses to JSON file
def save_expenses(expenses):

    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add Expense
def add_expense(expenses):

    print("\n========== ADD EXPENSE ==========")

    expense_id = max(
        (expense["id"] for expense in expenses),
        default=0
    ) + 1

    date = input("Enter expense date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Travel/Bills/Shopping/Other): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    expense = {
        "id": expense_id,
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully!")
    print("Expense ID:", expense_id)


# View All Expenses
def view_expenses(expenses):

    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print("------------------------------")
        print("ID:", expense["id"])
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Amount: ₹", expense["amount"])
        print("Description:", expense["description"])

    print("------------------------------")


# Edit Expense
def edit_expense(expenses):

    print("\n========== EDIT EXPENSE ==========")

    expense_id = int(input("Enter Expense ID to edit: "))

    for expense in expenses:

        if expense["id"] == expense_id:

            print("Expense found!")

            new_date = input("Enter new date: ")
            new_category = input("Enter new category: ")
            new_amount = float(input("Enter new amount: "))
            new_description = input("Enter new description: ")

            expense["date"] = new_date
            expense["category"] = new_category
            expense["amount"] = new_amount
            expense["description"] = new_description

            save_expenses(expenses)

            print("Expense updated successfully!")
            return

    print("Expense ID not found.")


# Delete Expense
def delete_expense(expenses):

    print("\n========== DELETE EXPENSE ==========")

    expense_id = int(input("Enter Expense ID to delete: "))

    for expense in expenses:

        if expense["id"] == expense_id:

            expenses.remove(expense)
            save_expenses(expenses)

            print("Expense deleted successfully!")
            return

    print("Expense ID not found.")
