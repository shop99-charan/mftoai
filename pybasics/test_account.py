from account import Account
#from day20 import Account

def test_deposit():
    account = Account("Asha", 500)
    account.deposit(200)
    assert account.balance == 700

def test_withdraw():
    account = Account("Asha", 500)
    account.withdraw(100)
    assert account.balance == 400

def test_no_overdraft():
    account = Account("Asha", 500)
    account.withdraw(1000)
    assert account.balance == 500

def test_statement():
    account = Account("Asha", 500)
    account.statement()
    assert account.statement() == "Asha: $500"
#Execute using the command in terminal "python -m pytest -v"