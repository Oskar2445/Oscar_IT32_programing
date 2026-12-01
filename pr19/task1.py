class Wallet:
    def __init__(self, owner, balance):
        if not owner or not owner.strip():
            raise ValueError("Owner name cannot be empty")

        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.owner = owner
        self.balance = round(balance, 2)


print("Teodorovych Oskar, IT-32")

wallet = Wallet("Oskar Teodorovych", 6000)

print("Wallet created successfully")
print("Owner:", wallet.owner)
print(f"Balance: {wallet.balance:.2f} UAH")

try:
    wallet1 = Wallet("", 1000)
except ValueError as error:
    print("Error:", error)

try:
    wallet2 = Wallet("Oskar Teodorovych", -500)
except ValueError as error:
    print("Error:", error)
