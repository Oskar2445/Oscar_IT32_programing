import csv
from pathlib import Path


class Expense:
    currency = "UAH"
    count = 0

    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

        Expense.count += 1

    @classmethod
    def set_currency(cls, code):
        if not isinstance(code, str) or not code.strip():
            raise ValueError("Invalid currency code")

        cls.currency = code.upper()

    @classmethod
    def from_csv_line(cls, line):
        date, category, amount, comment = (
            line.strip().split(";")
        )
        return cls(date, category, amount, comment)

    def describe(self):
        return (
            f"{self.category}: "
            f"{self.amount:.2f} {self.currency}"
        )


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with open(csv_path, "r", encoding="utf-8") as file:
    for line in file:
        if not line.strip() or line.startswith("#"):
            continue

        try:
            expenses.append(Expense.from_csv_line(line))
        except ValueError as error:
            print("Skipped:", error)

print("Created objects:", Expense.count)
print("Currency:", Expense.currency)

print("\nExpenses in UAH:")
for expense in expenses[:5]:
    print(expense.describe())

Expense.set_currency("USD")

print("\nExpenses after changing currency:")
for expense in expenses[:5]:
    print(expense.describe())

print("\nTotal objects:", Expense.count)
