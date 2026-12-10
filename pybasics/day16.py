# day16.py — transcribed from Charan's work-laptop photo, Dec 10, 2026
# His own code, not new code. Copy to mftoai/pybasics/ on the PC laptop and push from there only.
balances = [500, 2500, 800, 3000, 200, 1500, 2000, 3500]
big_doubled = [balance * 2 for balance in balances if balance > 1000]
print("Balances          :", balances)
print("Balances-Sorted   :", sorted(balances))
print("Over 1000,doubled,sorted:", sorted(big_doubled))
####
doubled = []
for x in balances:
    if x > 1000:
        doubled.append(x*2)
print("Doubled, sorted     :", sorted(doubled))
