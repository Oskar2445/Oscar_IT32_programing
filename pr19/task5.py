import gc


class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

        print(f"Wallet created for {self.owner}")

    def __del__(self):
        print(f"wallet of {self.owner} deleted")


print("Teodorovych Oskar, IT-32")

# Case 1: видалення єдиного посилання
print("\nCase 1: deleting wallet")

wallet = Wallet("Oskar Teodorovych", 6000)

del wallet
gc.collect()

# Case 2: існує друге посилання
print("\nCase 2: second reference")

wallet = Wallet("Oskar Teodorovych", 3000)
other = wallet

del wallet
gc.collect()

print("Wallet is still available through other")
print("Owner:", other.owner)

del other
gc.collect()

# Case 3: видалення наприкінці програми
print("\nCase 3: program ending")

wallet = Wallet("Oskar Teodorovych", 1500)

print("End of program")
