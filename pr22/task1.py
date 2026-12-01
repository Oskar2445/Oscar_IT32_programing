"""Завдання 1. Клас Money: гроші в копійках та перевантажені оператори."""
from functools import total_ordering


@total_ordering     # з __eq__ та __lt__ отримуємо також >, <=, >=
class Money:
    def __init__(self, amount, currency="UAH"):
        self.cents = round(amount * 100)
        self.currency = currency

    def _check_currency(self, other):
        if self.currency != other.currency:
            raise ValueError("different currencies")

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money((self.cents + other.cents) / 100, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money((self.cents - other.cents) / 100, self.currency)

    def __mul__(self, number):
        # множити гроші на гроші не має сенсу
        if not isinstance(number, (int, float)):
            return NotImplemented
        return Money(round(self.cents * number) / 100, self.currency)

    __rmul__ = __mul__      # 3 * Money(10)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.cents, self.currency) == (other.cents, other.currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return self.cents < other.cents

    def __hash__(self):
        return hash((self.cents, self.currency))

    def __str__(self):
        return f"{self.cents / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.cents / 100:.2f}, {self.currency!r})"


def main():
    print("Money(0.1) + Money(0.2) =", Money(0.1) + Money(0.2))
    print("Money(0.1) + Money(0.2) == Money(0.3):", Money(0.1) + Money(0.2) == Money(0.3))
    print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)
    print("Money(100) - Money(30.50) =", Money(100) - Money(30.50))
    print("Money(45) * 3 =", Money(45) * 3)
    print("3 * Money(45) =", 3 * Money(45))
    print("repr:", repr(Money(85.5)))
    print("Money(10) < Money(20):", Money(10) < Money(20))
    print("Money(10) > Money(20):", Money(10) > Money(20))
    try:
        Money(10) + Money(10, "USD")
    except ValueError as error:
        print("ValueError:", error)


if __name__ == "__main__":
    main()
