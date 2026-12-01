import csv
from pathlib import Path


class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = float(amount)

    def balance_change(self):
        return -self.amount


class Income:
    def __init__(self, category, amount):
        self.category = category
        self.amount = float(amount)

    def balance_change(self):
        return self.amount


class Transfer:
    def __init__(self, category, amount):
        self.category = category
        self.amount = float(amount)

    def balance_change(self):
        return 0.0


print("Teodorovych Oskar, IT-32")

csv_path = Path(__file__).parent / "data" / "expenses.csv"

transactions = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        transactions.append(
            Expense(row[1], float(row[2]))
        )

# Приклади доходу та переказу
transactions.append(Income("scholarship", 2600.00))
transactions.append(Income("part-time job", 1500.00))
transactions.append(Transfer("between own cards", 500.00))

income_total = 0.0
expenses_total = 0.0
transfers_total = 0.0
balance = 0.0

# Поліморфізм: усі об'єкти мають balance_change()
for transaction in transactions:
    change = transaction.balance_change()
    balance += change

    if change > 0:
        income_total += change
    elif change < 0:
        expenses_total += change
    else:
        transfers_total += change

print(f"income:    {income_total:10.2f}")
print(f"expenses:  {expenses_total:10.2f}")
print(f"transfers: {transfers_total:10.2f}")
print(f"balance:   {balance:10.2f}")
