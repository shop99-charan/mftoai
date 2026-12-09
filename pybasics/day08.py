# day08.py — transcribed from Charan's work-laptop photo, Dec 8, 2026
# His own code, not new code. Copy to mftoai/pybasics/ on the PC laptop and push from there only.
def calculate_tax(price):
    return price * 0.13

def format_money(amount):
    return f"${amount:.2f}"

#price = 100
price1 = 50
tax = calculate_tax(price1)
total = price1 + tax
print("Tax:", format_money(tax))
print("Total:", format_money(total))
