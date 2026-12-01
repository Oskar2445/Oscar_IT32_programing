from pathlib import Path
from datetime import datetime


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @staticmethod
    def is_valid_date(text):
        try:
            datetime.strptime(text, "%Y-%m-%d")
            return True
        except (ValueError, TypeError):
            return False

    @staticmethod
    def is_valid_amount(value):
        try:
            amount = float(value)
            return amount >= 0
        except (ValueError, TypeError):
            return False

    @classmethod
    def from_csv_line(cls, line):
        parts = line.strip().split(";")

        if len(parts) != 4:
            raise ValueError("Incorrect number of fields")

        date, category, amount, comment = parts

        if not cls.is_valid_date(date):
            raise ValueError("Invalid date")

        if not cls.is_valid_amount(amount):
            raise ValueError("Invalid amount")

        if not category.strip():
            raise ValueError("Empty category")

        return cls(date, category, float(amount), comment)


print("Teodorovych Oskar, IT-32")

print("\nValidation examples:")
print("2026-09-21:", Expense.is_valid_date("2026-09-21"))
print("2026-02-30:", Expense.is_valid_date("2026-02-30"))
print("85.50:", Expense.is_valid_amount("85.50"))
print("abc:", Expense.is_valid_amount("abc"))
print("-10:", Expense.is_valid_amount("-10"))

csv_path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with open(csv_path, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if not line.strip() or line.startswith("#"):
            continue

        try:
            expense = Expense.from_csv_line(line)
            expenses.append(expense)
        except ValueError as error:
            print(f"Skipped line {line_number}: {error}")

print("\nValid expenses:", len(expenses))

# Перевірка некоректного рядка
try:
    Expense.from_csv_line(
        "2026-02-30;food;abc;lunch"
    )
except ValueError as error:
    print("Invalid record:", error)
