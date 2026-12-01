"""Завдання 2. Сортування, сума та NotImplemented."""
from pathlib import Path
from typing import NamedTuple

from task1 import Money

DATA = Path(__file__).resolve().parent / "data" / "expenses.csv"


class Expense(NamedTuple):
    date: str
    category: str
    money: Money
    comment: str


class NaiveMoney(Money):
    """Для порівняння: додавання без перевірки типу."""

    def __add__(self, other):
        return Money((self.cents + other.cents) / 100, self.currency)


def load_expenses(path=DATA):
    expenses = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        date, category, amount, comment = line.split(";")
        expenses.append(Expense(date, category, Money(float(amount)), comment))
    return expenses


def main():
    items = [expense.money for expense in load_expenses()]
    print("sorted expenses:")
    for item in sorted(items):
        print(f"  {item}")
    print("count:", len(items))
    print("total:", sum(items, Money(0)))

    print("--- sum() without the start value")
    try:
        sum(items)      # починається з 0, а 0 + Money не визначено
    except TypeError as error:
        print("TypeError:", error)

    print("--- Money(10) + 5 without a type check")
    try:
        NaiveMoney(10) + 5
    except AttributeError as error:
        print("AttributeError:", error)

    print("--- Money(10) + 5 with NotImplemented")
    try:
        Money(10) + 5
    except TypeError as error:
        print("TypeError:", error)


if __name__ == "__main__":
    main()
