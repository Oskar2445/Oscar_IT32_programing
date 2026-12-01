import csv
from pathlib import Path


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

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"


class Expense:
    def __init__(self, date, category, amount, comment=""):
        self.date = date
        self.category = category
        self.amount = Money(amount)
        self.comment = comment

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.amount} | {self.comment}"
        )


class ExpenseBook:
    def __init__(self, expenses=None):
        self.expenses = list(expenses) if expenses else []

    def __len__(self):
        return len(self.expenses)

    def __contains__(self, category):
        return any(
            expense.category == category
            for expense in self.expenses
        )

    def __iter__(self):
        return iter(self.expenses)

    def __getitem__(self, index):
        return self.expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented

        return ExpenseBook(self.expenses + other.expenses)

    def total(self):
        result = Money(0)

        for expense in self.expenses:
            result = result + expense.amount

        return result

    def __str__(self):
        return (
            f"ExpenseBook: {len(self)} expenses, "
            f"total: {self.total()}"
        )


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

first_half = []
second_half = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expense = Expense(
            row[0], row[1], row[2], row[3]
        )

        day = int(row[0].split("-")[2])

        if day <= 15:
            first_half.append(expense)
        else:
            second_half.append(expense)

book1 = ExpenseBook(first_half)
book2 = ExpenseBook(second_half)

print("\nFirst half of the month:")
print(book1)

print("\nSecond half of the month:")
print(book2)

print("\nCombining books:")
combined = book1 + book2
print(combined)

print("\nLength:")
print("Book 1:", len(book1))
print("Book 2:", len(book2))
print("Combined:", len(combined))

print("\nCategory check:")
print("'food' in book:", "food" in combined)
print("'travel' in book:", "travel" in combined)

print("\nFirst expense:")
if len(combined) > 0:
    print(combined[0])

print("\nAll expenses:")
for expense in combined:
    print(expense)
