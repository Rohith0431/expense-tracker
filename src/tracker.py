from datetime import date
from tabulate import tabulate


# function to validate the input value
def validation(value, expense) -> None:
    if not value:
        print(f"{expense} cannot be empty")
        return


def validate_expenses(expenses: list[dict]) -> None:
    if not expenses:
        print("**********  expenses is empty  **********")
        return


# function to Add an expense to the list
def add_expense(expenses: list[dict]) -> None:
    print("\n********** Add a new expense  **********")

    amount_value = input("Amount (e.g., 150.00): ").strip()
    category = input("Category (e.g., Food/Travel/Rent/Groceries): ").strip()
    description = input("Description (e.g., Uber/Rapido/Lyft): ").strip()

    validation(amount_value, "Amount")

    try:
        amount = float(amount_value)
    except ValueError:
        print("Amount must be a number")
        return

    if amount <= 0:
        print("**********  Amount must be greater than 0  **********")
        return

    validation(category, "Category")

    expense = {
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "description": description,
    }

    expenses.append(expense)
    print("********* Expense added successfully *********")


# function to List all the expenses entered or saved
def list_expenses(expenses):
    print("\n**********  All Expenses  **********")

    validate_expenses(expenses)

    rows = []
    for expense in expenses:
        rows.append(
            [
                expense["date"],
                expense["amount"],
                expense["category"],
                expense["description"],
            ]
        )

    print(
        tabulate(
            rows, headers=["Date", "Amount", "Category", "Description"], tablefmt="grid"
        )
    )


# function to calculate total spending for the given details
def total_spending(expenses: list[dict]) -> None:
    validate_expenses(expenses)

    total_spend = 0.0
    for expense in expenses:
        total_spend += float(expense["amount"])

    print(f"\nTotal Spending: Rs {total_spend:.2f}")


# function to show spending of money by category
def show_spending_category_summary(expenses: list[dict]) -> None:
    validate_expenses(expenses)

    summary = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        summary[category] = summary.get(category, 0.0) + amount

    rows = []
    for cat, amt in summary.items():
        rows.append([cat, f"Rs {amt:.2f}"])

    print(tabulate(rows, headers=["Category", "Total"], tablefmt="grid"))
