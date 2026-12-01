"""Завдання 3. Колекція витрат ExpenseBook."""
from task1 import Money
from task2 import load_expenses

# Усі мої витрати зроблені в першій половині місяця, тому межу взято
# посередині періоду даних. Для поділу за половинами місяця вкажіть 15.
SPLIT_DAY = 5


class ExpenseBook:
    def __init__(self, expenses=()):
        self._expenses = list(expenses)

    def total(self):
        return sum((expense.money for expense in self._expenses), Money(0))

    def __len__(self):
        return len(self._expenses)

    def __contains__(self, category):
        return any(expense.category == category for expense in self._expenses)

    def __iter__(self):
        return iter(self._expenses)

    def __getitem__(self, index):
        return self._expenses[index]

    def __add__(self, other):
        if not isinstance(other, ExpenseBook):
            return NotImplemented
        # type(self): нащадок після додавання лишається нащадком
        return type(self)(self._expenses + other._expenses)

    def __str__(self):
        if not self:
            return "empty book"
        dates = [expense.date for expense in self]
        return (f"{len(self)} expenses, {min(dates)} .. {max(dates)}, "
                f"total {self.total()}")


def split_by_day(expenses, day, cls=ExpenseBook):
    """Ділить витрати на дві книги: до дня day включно та після нього."""
    first = cls(e for e in expenses if int(e.date[-2:]) <= day)
    second = cls(e for e in expenses if int(e.date[-2:]) > day)
    return first, second


def main():
    first, second = split_by_day(load_expenses(), SPLIT_DAY)
    book = first + second
    print("book1:", first)
    print("book2:", second)
    print("book1 + book2:", book)
    print(f"len: {len(first)} + {len(second)} = {len(book)}:",
          len(first) + len(second) == len(book))
    print('"food" in book:', "food" in book)
    print('"travel" in book:', "travel" in book)
    first_expense = book[0]
    print("book[0]:", first_expense.date, first_expense.category, first_expense.money)
    print("--- for expense in book")
    for expense in book:
        print(f"{expense.date}  {expense.category:<14}{str(expense.money):>12}  {expense.comment}")


if __name__ == "__main__":
    main()
