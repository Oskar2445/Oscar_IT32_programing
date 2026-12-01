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

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.cents == other.cents
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("different currencies")

        return self.cents < other.cents

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, {self.currency!r})"


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

items = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        items.append(Money(float(row[2])))

print("\nExpenses sorted by amount:")
for item in sorted(items):
    print(item)

total = sum(items, Money(0))

print("\nTotal expenses:", total)
print("Number of expenses:", len(items))

print("\nUnsupported operation Money(10) + 5:")
try:
    result = Money(10) + 5
    print(result)
except TypeError as error:
    print("TypeError:", error)

print("\nExplanation:")
print(
    "The second argument Money(0) initializes the sum "
    "with a Money object instead of integer zero."
)
print(
    "NotImplemented tells Python that this operand type "
    "is not supported. Python then raises TypeError."
)
