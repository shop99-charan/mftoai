total = 0
for number in range(1, 101):
    total = total + number
print("Sum 1 to 100:", total)

number = 1
while number <= 100:
    if number % 2 == 0:
        print("While Loop-Even:", number)
    number = number + 1

n=0
for n in range(1,101):
    if n%2==0:
        print("For Loop-Even:",n)
        n=n+1