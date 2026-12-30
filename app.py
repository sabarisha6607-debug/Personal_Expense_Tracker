
from expense_manager import (
    add_expense,
    view_expenses,
    edit_expense,
    delete_expense,
    load_expenses
)

expenses = load_expenses()

while True:

    print("\n===================================")
    print("      PERSONAL EXPENSE TRACKER")
    print("===================================")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Expense Summary")
    print("6. Exit")

    print("===================================")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        edit_expense(expenses)

    elif choice == "4":
        delete_expense(expenses)

    elif choice == "5":
        print("\n========== EXPENSE SUMMARY ==========")

        if not expenses:
            print("No expenses found.")

        else:
            total = sum(expense["amount"] for expense in expenses)

            print("Total Expenses:", len(expenses))
            print("Total Amount: ₹", total)

    elif choice == "6":
        print("\nThank you for using Personal Expense Tracker!")
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")

