class Wallet:
    def __init__(self, owner, balance):
        if not owner or not owner.strip():
            raise ValueError("Owner name cannot be empty")

        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.owner = owner
        self.__balance = round(balance, 2)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.__balance = round(self.__balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")

        if amount > self.__balance:
            raise ValueError("Not enough money")

        self.__balance = round(self.__balance - amount, 2)


print("Teodorovych Oskar, IT-32")

wallet = Wallet("Oskar Teodorovych", 6000)

print("Owner:", wallet.owner)

wallet.deposit(500)
print("After deposit:", wallet._Wallet__balance)

wallet.withdraw(200)
print("After withdrawal:", wallet._Wallet__balance)

try:
    print(wallet.__balance)
except AttributeError as error:
    print("Private attribute error:", error)

print("Balance through name mangling:",
      wallet._Wallet__balance)

print("\nExplanation:")
print(
    "Python changes __balance into _Wallet__balance. "
    "This is called name mangling."
)
print(
    "It helps avoid accidental access and name conflicts, "
    "but it is not complete protection."
)
