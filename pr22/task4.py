import csv
from pathlib import Path


BUDGET = 6000.00  # Замініть на свій реальний місячний бюджет


class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(float(amount) * 100)
        self.currency = currency.upper()

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("different currencies")

        return Money(
            (self.cents + other.cents) / 100,
            self.currency
        )

    def __gt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("different currencies")

        return self.cents > other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = Money(amount)
        self.comment = comment


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = list(expenses) if expenses else []

    def total(self):
        result = Money(0)

        for expense in self.expenses:
            result = result + expense.amount

        return result

    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented

        return self.total() > budget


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

        expenses.append(
            Expense(row[0], row[1], row[2], row[3])
        )

book = ExpenseBook(expenses)
budget = Money(BUDGET)

print("\nMonthly expenses:", book.total())
print("Monthly budget:", budget)

if book > budget:
    print("Warning: expenses exceed the budget!")
else:
    print("You are within your budget.")

remaining = budget.cents - book.total().cents

print(f"Remaining budget: {remaining / 100:.2f} UAH")
