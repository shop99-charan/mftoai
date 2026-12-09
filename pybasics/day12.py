import csv

with open("accounts.csv") as f:
    reader = csv.DictReader(f)
    rows = [row for row in reader if int(row["balance"]) < 0]
    print(rows)

with open("negative.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "balance"])
    writer.writeheader()
    writer.writerows(rows)

print("Wrote", len(rows), "rows to negative.csv")

