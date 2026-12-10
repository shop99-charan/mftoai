class Account1:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Not enough money")

account = Account1("Asha", 500)
print("Initial Balance: ",account.balance)
account.deposit(200)
print(f"{account.name}: ${account.balance}")
account.withdraw(100)
print(f"{account.name}: ${account.balance}")
account.withdraw(1000)
print(f"{account.name}: ${account.balance}")
