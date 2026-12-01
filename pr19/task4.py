import csv
from pathlib import Path


class Wallet:
    def __init__(self, owner, balance):
        if not owner or not owner.strip():
            raise ValueError("Owner cannot be empty")

        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.__balance = round(balance, 2)

    @property
    def balance(self):
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.__balance:
            raise ValueError("Not enough money")

        self.__balance = round(self.__balance - amount, 2)


print("Teodorovych Oskar, IT-32")

# Початковий місячний бюджет
MONTHLY_BUDGET = 6000.00

wallet = Wallet("Oskar Teodorovych", MONTHLY_BUDGET)

csv_path = Path(__file__).parent / "data" / "expenses.csv"

print("Owner:", wallet.owner)
print(f"Initial budget: {wallet.balance:.2f} UAH")

processed = 0
total_spent = 0.0

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")

    for row in reader:
        if not row or row[0].startswith("#"):
            continue

        if len(row) != 4:
            continue

        expense_date, category, amount, comment = row
        amount = float(amount)

        try:
            wallet.withdraw(amount)
            total_spent += amount
            processed += 1

            print(
                f"Paid: {expense_date} "
                f"{category} {amount:.2f} UAH"
            )

        except ValueError as error:
            print(
                f"Cannot pay for expense: "
                f"{expense_date} {category} {amount:.2f}"
            )
            print("Reason:", error)
            break

print("\nSummary:")
print("Processed expenses:", processed)
print(f"Total spent: {total_spent:.2f} UAH")
print(f"Remaining balance: {wallet.balance:.2f} UAH")
print(
    f"Expected balance: "
    f"{MONTHLY_BUDGET - total_spent:.2f} UAH"
)
