"""Завдання 4. Порівняння книги витрат з бюджетом."""
from task1 import Money
from task2 import load_expenses
from task3 import ExpenseBook

BUDGET = Money(5000)    # ЗАМІНІТЬ на свій місячний бюджет


class BudgetBook(ExpenseBook):
    def __gt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() > budget

    def __lt__(self, budget):
        if not isinstance(budget, Money):
            return NotImplemented
        return self.total() < budget


def main():
    book = BudgetBook(load_expenses())
    print("total: ", book.total())
    print("budget:", BUDGET)
    print("book > budget:", book > BUDGET)
    if book > BUDGET:
        print("over budget by", book.total() - BUDGET)
    else:
        print("within budget, left", BUDGET - book.total())


if __name__ == "__main__":
    main()
