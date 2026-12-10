price = float(input("Price: "))
tax = price * 0.13
total = price + tax
print(f"Price: ${price:.2f}")
print(f"Tax (13%): ${tax:.2f}")
print(f"Total: ${total:.2f}")