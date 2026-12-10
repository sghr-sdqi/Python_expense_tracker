import json
import os

balance = 1000
expenses = []
FILE_NAME = "expenses.json"


def load_expenses():
    global expenses

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)


def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    name = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses found!")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            index,
            expense["name"],
            expense["amount"],
            expense["category"]
        )


def total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses:", total)


def remaining_balance():
    total = sum(expense["amount"] for expense in expenses)
    print("Remaining Balance:", balance - total)


def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses()
            print(removed["name"], "deleted successfully!")
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")


def main():
    load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expenses")
        print("4. Show Remaining Balance")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            remaining_balance()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()