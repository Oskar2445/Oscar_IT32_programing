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


class ExpenseBook:
    def __init__(self):
        self.expenses = []

    def add(self, expense):
        self.expenses.append(expense)

    def total(self):
        return round(
            sum(expense.amount for expense in self.expenses),
            2
        )

    def by_category(self, category):
        return round(
            sum(
                expense.amount
                for expense in self.expenses
                if expense.category == category
            ),
            2
        )

    def top(self, n):
        return sorted(
            self.expenses,
            key=lambda expense: expense.amount,
            reverse=True
        )[:n]


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

book = ExpenseBook()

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

        book.add(expense)


print("Number of expenses:", len(book.expenses))
print(f"Total expenses: {book.total():.2f} UAH")

categories = sorted(
    set(expense.category for expense in book.expenses)
)

print("\nTotals by category:")

for category in categories:
    print(f"{category}: {book.by_category(category):.2f} UAH")

print("\nTop 5 expenses:")

for expense in book.top(5):
    print(expense.describe())

# Перевірка додавання нового об'єкта
new_expense = Expense(
    "2026-09-21",
    "food",
    45.00,
    "extra meal"
)

book.add(new_expense)

print("\nAfter adding a new expense:")
print(f"Total: {book.total():.2f} UAH")
print("Number of expenses:", len(book.expenses))
