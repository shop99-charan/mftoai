import csv

def load_accounts(filename):
    try:
        with open(filename) as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []

def print_low_balance(accounts):
    for account in accounts:
        if int(account["balance"]) < 1000:
            print(f"{account['name']}: ${account['balance']}")

accounts = load_accounts("accounts.csv")
print("Accounts:",accounts)
print_low_balance(accounts)