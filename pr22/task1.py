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

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise ValueError("different currencies")

        return Money(
            (self.cents - other.cents) / 100,
            self.currency
        )

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return Money(
            self.cents * number / 100,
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
        return (
            f"Money({self.cents / 100:.2f}, "
            f"{self.currency!r})"
        )


print("Teodorovych Oskar, IT-32")

first = Money(0.1)
second = Money(0.2)
third = Money(0.3)

print("\nAddition:")
print(first, "+", second, "=", first + second)

print("\nExact comparison:")
print("Money(0.1) + Money(0.2) == Money(0.3):",
      first + second == third)

print("\nFloat comparison:")
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)

print("\nSubtraction:")
print(Money(100) - Money(25.50))

print("\nMultiplication:")
print(Money(100) * 3)

print("\nEquality:")
print(Money(100) == Money(100))

print("\nLess than:")
print(Money(50) < Money(100))

print("\nRepresentation:")
print(repr(Money(125.50)))

print("\nDifferent currencies:")
try:
    print(Money(100, "UAH") + Money(100, "USD"))
except ValueError as error:
    print("Error:", error)
