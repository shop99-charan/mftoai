filename="no-such-file2.txt"
try:
    with open(filename) as f:
        print(f.read())
except FileNotFoundError:
    print("File not found: ", filename)
    print(f"File {filename} not found: ")

try:
    number = int(input("Type a number: "))
    print("You typed:", number)
except ValueError:
    print("That is not a number. Please type digits only.")