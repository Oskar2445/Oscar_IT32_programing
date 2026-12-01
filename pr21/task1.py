import csv
import json
from pathlib import Path
from datetime import date


OWNER = "Teodorovych Oskar"
GROUP = "IT-32"
BIRTH_DATE = "2007-01-01"  # Замініть на свою дату народження


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    @classmethod
    def from_csv_line(cls, line):
        date_value, category, amount, comment = (
            line.strip().split(";")
        )
        return cls(date_value, category, float(amount), comment)

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["date"],
            data["category"],
            data["amount"],
            data.get("comment", "")
        )

    @classmethod
    def from_input(cls):
        date_value = input("Date (YYYY-MM-DD): ")
        category = input("Category: ")
        amount = float(input("Amount: "))
        comment = input("Comment: ")

        return cls(date_value, category, amount, comment)

    def describe(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.amount:.2f} | {self.comment}"
        )


print(f"{OWNER}, {GROUP}")
print("Birth date:", BIRTH_DATE)

csv_path = Path(__file__).parent / "data" / "expenses.csv"
json_path = Path(__file__).parent / "data" / "expenses.json"

csv_expenses = []
with open(csv_path, "r", encoding="utf-8") as file:
    for line in file:
        if not line.strip() or line.startswith("#"):
            continue
        csv_expenses.append(Expense.from_csv_line(line))

with open(json_path, "r", encoding="utf-8") as file:
    json_data = json.load(file)

json_expenses = [
    Expense.from_dict(item) for item in json_data
]

print("\nCSV records:", len(csv_expenses))
print("JSON records:", len(json_expenses))

print("\nFirst CSV expense:")
print(csv_expenses[0].describe())

print("\nFirst JSON expense:")
print(json_expenses[0].describe())

print("\nData comparison:")
print(
    csv_expenses[0].describe()
    == json_expenses[0].describe()
)

print("\nAll expenses loaded successfully.")
