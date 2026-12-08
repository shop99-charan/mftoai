accounts = [
    {"name": "Salah", "balance": 1500},
    {"name": "Gerrard", "balance": 1001},
    {"name": "Torres", "balance": 999},
]
for account in accounts:
    if account["balance"] < 1000:
        print(f"{account['name']}: ${account['balance']}")