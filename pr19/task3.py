class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def owner(self):
        return self.__owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Owner cannot be empty")

        self.__owner = value.strip()

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")

        self.__balance = round(value, 2)

    @property
    def is_empty(self):
        return self.__balance == 0


print("Teodorovych Oskar, IT-32")

wallet = Wallet("Oskar Teodorovych", 1500)

print("Owner:", wallet.owner)
print("Balance:", wallet.balance)
print("Is empty:", wallet.is_empty)

wallet.balance = 1200.555
print("New balance:", wallet.balance)

try:
    wallet.balance = -100
except ValueError as error:
    print("Balance error:", error)

try:
    wallet.owner = ""
except ValueError as error:
    print("Owner error:", error)

try:
    wallet.is_empty = True
except AttributeError as error:
    print("Property error:", error)

print("Final owner:", wallet.owner)
print("Final balance:", wallet.balance)
print("Is empty:", wallet.is_empty)
