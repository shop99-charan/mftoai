# Day 20 in the plan is the Account class with a statement() method;
# Day 21 asks for this class to live in account.py, which is what he did.
class Account:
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

    def statement(self):
        return f"{self.name}: ${self.balance}"
        #print(f"{self.name}: ${self.balance}")

mike = Account("Mike", 750)
kim = Account("Kim", 1000)
mike.deposit(1500)
kim.withdraw(200)
print(mike.statement())
print(kim.statement())
mike.withdraw(1000)
i=mike.statement()
print("Print-1",i)
print("Print-2",Account("Mike", 700).statement())
