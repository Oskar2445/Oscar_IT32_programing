import csv
from pathlib import Path
from datetime import datetime


class Expense:
    def __init__(self, date, category, amount, comment):
        self.date = date
        self.category = category
        self.amount = float(amount)
        self.comment = comment

    def is_big(self, limit):
        return self.amount > limit

    def describe(self):
        formatted_date = datetime.strptime(
            self.date, "%Y-%m-%d"
        ).strftime("%d.%m.%Y")

        return (
            f"{formatted_date} {self.category} "
            f"{self.amount:.2f} ({self.comment})"
        )


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

expenses = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expense = Expense(
            row[0],
            row[1],
            row[2],
            row[3]
        )

        expenses.append(expense)


limit = 100

print("Total expenses:", len(expenses))
print(f"\nLarge expenses (over {limit} UAH):")

for expense in expenses:
    if expense.is_big(limit):
        print(expense.describe())
