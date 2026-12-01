import csv
from pathlib import Path


class Expense:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category
        self.amount = float(amount)

    def monthly_cost(self):
        return self.amount


class RecurringExpense(Expense):
    def __init__(
        self, date, category, amount, times_per_month
    ):
        super().__init__(date, category, amount)

        if times_per_month < 1:
            raise ValueError("times_per_month must be positive")

        self.times_per_month = times_per_month

    def monthly_cost(self):
        return round(
            super().monthly_cost() * self.times_per_month,
            2
        )


class SharedExpense(Expense):
    def __init__(self, date, category, amount, people):
        super().__init__(date, category, amount)

        if people < 1:
            raise ValueError("people must be positive")

        self.people = people

    def monthly_cost(self):
        return round(
            super().monthly_cost() / self.people,
            2
        )


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

records = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) == 4:
            records.append(row)

if len(records) < 4:
    raise ValueError("CSV must contain at least four expense records")

# Дві регулярні витрати на основі сум із CSV
expenses = [
    RecurringExpense(
        records[1][0], records[1][1],
        records[1][2], 20
    ),
    RecurringExpense(
        records[5][0], records[5][1],
        records[5][2], 20
    ),

    # Дві спільні витрати на основі сум із CSV
    SharedExpense(
        records[3][0], records[3][1],
        records[3][2], 2
    ),
    SharedExpense(
        records[7][0], records[7][1],
        records[7][2], 2
    )
]

print("\nMonthly expenses:")

total = 0

for expense in expenses:
    cost = expense.monthly_cost()
    total += cost

    print(
        f"{expense.category}: "
        f"{cost:.2f} UAH"
    )

print(f"\nTotal monthly cost: {total:.2f} UAH")
