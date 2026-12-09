with open("jobs.txt") as f:
    for line in f:
        print(line.strip())

with open("jobs.txt") as f1:
    for number, line in enumerate(f1, start=1):
        print(f"{number}: {line.strip()}")
