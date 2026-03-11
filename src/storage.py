import json
import os

DIR = os.path.join(os.path.dirname(__file__), "..", "data")
DATA_FILE = os.path.join(DIR, "expenses.json")


# function to check whether the file exists before loading or adding an expense
def file_exists() -> None:
    os.makedirs(DIR, exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)


# function to save an expense to the expenses array in the file
def save_expenses(expenses: list[dict]) -> None:
    file_exists()
    with open("./data/expenses.json", "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


# function to load all the expenses before adding or saving an expense
def load_expenses() -> list[dict]:
    file_exists()
    with open("./data/expenses.json", "r", encoding="utf-8") as f:
        expenses = json.load(f)
        return expenses
