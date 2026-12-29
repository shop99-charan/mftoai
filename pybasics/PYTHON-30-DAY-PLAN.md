# Python in 30 Days — Track A Foundation
**For:** Charan — experienced developer (COBOL/DB2/JCL/IMS), learning Python for Modernization Architect exit
**Built:** Mon Dec 7, 2026 (America/Toronto)
**Time:** 30-60 min/day, 30 days (Days 1-30, ~15-30 hours total)
**Status:** Plan only. No course purchased. Updated Dec 7, 2026 with work/personal laptop rules, Windows setup, folder structure, and checkpoint pass rules. Expanded Dec 7, 2026 into full daily lessons: each day has Goal, Syntax, Example, Expected output, Exercise, and Check.

## Work laptop vs personal laptop (Dec 7, 2026) — read this before sending this plan anywhere

- **Personal PC (only machine that pushes to GitHub):** Python 3.14.3, VS Code, Git 2.56.1.2 with VS Code as Git's default editor. Repo: `shop99-charan/mftoai`.
- **Work laptop:** VS Code + Python, but no Muse access, and **never push code from the work laptop to outside GitHub** — enterprise policy violation. Work-laptop days are validated by test cases + quiz in the Phase-1 Python chat, plus a photo of the screen if work policy allows it.
- **Folder structure (both laptops, same names):** `mftoai/pybasics/day01.py`, `day02.py`, and so on. Keep filenames identical so work and personal copies stay in sync.
- **Day 30 gate and final project (Days 26-30):** personal laptop only, with full code check. No pass on work-laptop validation alone.

## Checkpoint pass rule (Days 7, 14, 21)

A checkpoint day counts as passed only if all three are true: (1) the program runs without error, (2) the output matches the expected output, (3) you can explain each line in your own words. If any one fails, repeat that week's weak days before moving on.

## Honest expectation (coach's note)

30 days at 30-60 min/day gives a **strong foundation**, not job-ready fluency. You will be able to write, read, debug, test, and explain Python, use files/APIs, and build a small CLI project. That is exactly what Weeks 5-8 (FastAPI/Docker) and Weeks 9-12 (LLM/RAG, BRE prototype) in your Track A 90-day plan need.

Rule for all 30 days: **write code yourself first, no Copilot generation.** Copilot for explanation *after* you tried is fine. If you copy-paste a solution, the day does not count.

Setup (Day 0, 30 min, before Day 1): Install Python 3.12+ (personal PC is on 3.14.3), VS Code + Python extension, Git with VS Code as Git's default editor, create folder `pybasics`, create venv. Windows commands:
```
python --version
python -m venv venv
.\venv\Scripts\activate
pip install requests pytest
python -c "print('hello')"
```
Run a `print("hello")` file to confirm setup.

## How to use each day

Each day follows the same order. Read the Syntax, type the Example yourself and run it, compare your output to Expected output, then do the Exercise without looking at the Example's answer. The Check at the end is how you know the day counts. All numbers in examples are illustrative — they are made-up teaching numbers, labelled where they appear, so you can see the maths. Replace them with your own numbers in the Exercise.

---

## Week 1 — Think in Python (Days 1-7)
Goal: syntax, variables, control flow, functions. You already know logic from COBOL — learn Python spelling.

### Day 1 — Setup + print, variables, types

**Goal:** By end of day, you can run a Python file and store a name (text), an age (whole number), and a job (text) in variables, then print them.

**Syntax:**
- A variable stores a value. The form is `name = value`. The `=` sign here means "store", not "equals". Example: `name = "Charan"` stores the text Charan in a variable called `name`.
- Text is called a string, written in quotes: `"Charan"`. A whole number is called an int: `41`. A number with a decimal point is called a float: `3.76`. True/False is called a bool: `True`.
- `print(...)` shows something on the screen. `print(name)` shows the value stored in `name`.
- An f-string lets you put a variable inside text. It starts with `f` before the opening quote, and the variable goes in curly braces: `f"Hello {name}"`. Python replaces `{name}` with the stored value.
- Python does not need you to declare a type first. In COBOL you would write `01 NAME PIC X(20).` In Python you just write `name = "Charan"` and Python works out it is text.

**Example:** Save this as `day01.py` and run it with `python day01.py`.
```python
name = "Charan"
age = 41
job = "Developer"
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Job: {job}")
print(type(age))
```
The numbers here are illustrative: age 41 is Charan's illustrative age from the trip planning, used only as a teaching value. `type(age)` asks Python what kind of value `age` holds.

**Expected output:**
```
Name: Charan
Age: 41
Job: Developer
<class 'int'>
```
`<class 'int'>` is Python's way of saying the value is an int (whole number).

**Exercise:**
1. Create `day01.py` with three variables: your name (text), your age (whole number), and your job (text). Use your real values.
2. Print all three, one per line, using f-strings, in the form `Name: ...`, `Age: ...`, `Job: ...`.
3. Add one line that prints the type of your age variable, using `type(age)`.
4. Run it. Then change only the age value to one more than before (illustrative: if your age was 41, change it to 42), save, and run it again. The printed age must change; the name and job must stay the same.

**Check:** The program runs without error. The first run shows your name, age, and job. The second run shows the new age only. You can explain, in your own words, what a variable is, what `print` does, and what the `f` in an f-string does.

### Day 2 — Numbers, strings, input

**Goal:** By end of day, you can do maths with numbers, ask the user to type a value, and print money formatted to 2 decimal places.

**Syntax:**
- Maths uses the usual signs: `+` add, `-` subtract, `*` multiply, `/` divide. `100 * 1.13` means 100 times 1.13.
- `input("...")` asks the user to type something and waits. Whatever the user types comes back as text (a string), even if they typed digits. To use it as a number, convert it: `float(input("Price: "))` turns the typed text into a decimal number. `int(...)` turns it into a whole number.
- To format a number to 2 decimal places inside an f-string, write `:.2f` inside the braces: `f"Total: ${total:.2f}"`. The `.2f` means "2 digits after the decimal point, fixed format". So 113.0 prints as `113.00`.
- `+` between two strings joins them: `"Hello " + "Charan"` gives `"Hello Charan"`. This is called concatenation. It does not add numbers.

**Example:** Save as `day02.py`. When it asks for a price, type `100` and press Enter.
```python
price = float(input("Price: "))
tax = price * 0.13
total = price + tax
print(f"Price: ${price:.2f}")
print(f"Tax (13%): ${tax:.2f}")
print(f"Total: ${total:.2f}")
```
The numbers here are illustrative: price $100 is a made-up teaching price, and 13% is the Ontario HST rate used in the original plan. Tax is $100 × 0.13 = $13.00. Total is $100 + $13.00 = $113.00.

**Expected output:** (after you type `100`)
```
Price: $100.00
Tax (13%): $13.00
Total: $113.00
```
Your typed `100` appears on the input line before the printed lines, depending on your terminal. The three printed lines must match above.

**Exercise:**
1. Write a program that asks the user for a price with `input("Price: ")`.
2. Convert the answer to a float, calculate 13% HST (multiply by 0.13), and add it to the price to get the total.
3. Print the total formatted to 2 decimal places, in the form `Total: $113.00` for the illustrative price $100.
4. Test it twice: once with price 100 (illustrative — expect Total: $113.00), and once with price 50 (illustrative — 13% of 50 is $6.50, so expect Total: $56.50).

**Check:** The program runs without error. For price 100 it prints Total: $113.00. For price 50 it prints Total: $56.50. You can explain why `input` needs `float(...)` around it, and what `:.2f` does.

### Day 3 — Lists

**Goal:** By end of day, you can store an ordered group of values in a list, add one, remove one, and print the first and last items.

**Syntax:**
- A list holds several values in order, inside square brackets, separated by commas: `jobs = ["JOB-A", "JOB-B", "JOB-C"]`. In COBOL this is like a table (an OCCURS group) — one variable holding many items in order.
- Positions in a list start at 0, not 1. So `jobs[0]` is the first item, `jobs[1]` is the second. `jobs[-1]` is the last item — minus 1 means "count back from the end".
- `jobs.append("JOB-D")` adds a value to the end of the list. `append` is a method — a built-in action that belongs to the list. You write it as `list_name.append(value)`.
- `jobs.remove("JOB-B")` removes the first item with that exact value. `len(jobs)` tells you how many items are in the list.
- A list can be changed after you make it. That is different from a tuple (Day 15), which cannot be changed.

**Example:** Save as `day03.py` and run it.
```python
jobs = ["PAYROLL", "BILLING", "REPORTS"]
jobs.append("BACKUP")
jobs.remove("BILLING")
print(jobs)
print("First:", jobs[0])
print("Last:", jobs[-1])
print("Count:", len(jobs))
```
The job names here are illustrative batch-job names, used only as teaching values. Start: 3 jobs. After adding BACKUP: 4 jobs. After removing BILLING: 3 jobs left — PAYROLL, REPORTS, BACKUP.

**Expected output:**
```
['PAYROLL', 'REPORTS', 'BACKUP']
First: PAYROLL
Last: BACKUP
Count: 3
```
Python prints a list with square brackets and quotes around each text item. That is normal.

**Exercise:**
1. Make a list of 5 batch jobs (use your own names, for example illustrative names like JOB1 to JOB5, or real batch names you know).
2. Add 1 more job with `append`.
3. Remove 1 job with `remove`.
4. Print the whole list, then print only the first item (`[0]`) and only the last item (`[-1]`).
5. Check: after adding 1 and removing 1, the count from `len(...)` must be 5 again.

**Check:** The program runs without error. The printed list has 5 items. The first printed item is the first job you listed, and the last printed item is the last job remaining. You can explain why the first item is `[0]` and not `[1]`, and what `append` and `remove` do.

### Day 4 — Dictionaries

**Goal:** By end of day, you can store labelled data in a dictionary, add a new label, change a value, and print values by their label.

**Syntax:**
- A dictionary holds pairs: a key (the label) and a value (the data). It uses curly braces: `emp = {"name": "Charan", "id": 101}`. In COBOL this is like a record — one record with named fields. The key is the field name, the value is the field content.
- To get a value, write the key in square brackets: `emp["name"]` gives `"Charan"`. The key must match exactly, including upper/lower case.
- To add a new pair, assign to a new key: `emp["dept"] = "Mainframe"`. To change an existing value, assign to an existing key: `emp["id"] = 102`. Python does not tell you whether you added or changed — the same `=` line does both.
- `emp.keys()` gives all the labels. `emp.values()` gives all the values. You will use these more in later days; today just know they exist.

**Example:** Save as `day04.py` and run it.
```python
emp = {"name": "Charan", "id": 101}
emp["dept"] = "Mainframe"
emp["id"] = 102
print(emp["name"])
print(emp["dept"])
print(emp["id"])
print(emp)
```
The numbers here are illustrative: id 101 is a made-up teaching id, changed to 102 to show that assigning to an existing key replaces the old value. The department "Mainframe" is illustrative, from Charan's own job area.

**Expected output:**
```
Charan
Mainframe
102
{'name': 'Charan', 'id': 102, 'dept': 'Mainframe'}
```
The last line prints the whole dictionary. Python shows it with curly braces, single quotes, and the pairs in the order you added them.

**Exercise:**
1. Create a dictionary for an employee with keys `name` and `id`. Use illustrative values, for example name "Charan" and id 101.
2. Add a new key `dept` with a value of your choice.
3. Change the `id` value to a different number (illustrative: from 101 to 102).
4. Print each value by its key, one per line: first the name, then the dept, then the id.
5. Print the whole dictionary on a final line and check the id shows the new number, not the old one.

**Check:** The program runs without error. The printed id is the new number. The dept line shows the value you added. You can explain the difference between a list (items in order, found by position) and a dictionary (items by label, found by key).

### Day 5 — if / elif / else

**Goal:** By end of day, you can branch on a value: run one block of code when a condition is true, and a different block when it is not.

**Syntax:**
- `if` tests a condition. The form is:
```python
if score >= 90:
    print("A")
```
The colon `:` ends the test line. The lines under it must be indented — 4 spaces is the standard. Indentation is how Python knows which lines belong to the `if`. In COBOL this is like `IF SCORE >= 90 ... END-IF`, except Python uses indentation instead of END-IF.
- `elif` means "else if" — it tests a second condition only if the first one was false. `else` runs when none of the conditions above it were true. You can have one `if`, as many `elif` lines as you need, and at most one `else`, in that order.
- Comparisons: `>=` means greater than or equal to, `>` greater than, `<` less than, `<=` less than or equal to, `==` equal to, `!=` not equal to. Note `==` (two signs) tests equality; a single `=` stores a value and is a different thing.
- Python checks the conditions from the top and stops at the first true one. Order matters: test the highest grade first, or a score of 95 would match `>= 60` first and give the wrong grade.

**Example:** Save as `day05.py` and run it.
```python
score = 85
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "Fail"
print(f"Score: {score}, Grade: {grade}")
```
The score 85 here is illustrative — a made-up teaching score. 85 is not >= 90, so the first test is false. It is >= 75, so the second test is true, grade becomes "B", and Python skips the rest.

**Expected output:**
```
Score: 85, Grade: B
```

**Exercise:**
1. Write a program that stores a score in a variable (start with an illustrative score of 85).
2. Use `if` / `elif` / `else` to set a grade: score >= 90 is "A", >= 75 is "B", >= 60 is "C", anything else is "Fail".
3. Print the score and the grade in the form `Score: 85, Grade: B`.
4. Test 4 values by changing the score and re-running each time: illustrative scores 95 (expect A), 80 (expect B), 65 (expect C), and 40 (expect Fail). Write down each result and check it matches.

**Check:** The program runs without error. All 4 test scores give the right grade: 95 → A, 80 → B, 65 → C, 40 → Fail. You can explain why the tests must be in order from highest to lowest, and what would go wrong if `>= 60` came first.

### Day 6 — for + while loops

**Goal:** By end of day, you can repeat work with a `for` loop over a known set of values, and with a `while` loop that repeats until a condition changes.

**Syntax:**
- A `for` loop runs once for each item in a group. The form is:
```python
for number in range(1, 101):
    total = total + number
```
`range(1, 101)` means the numbers 1, 2, 3, ... up to 100. The second number, 101, is not included — `range` stops one before it. This is a common trip-up; remember it.
- A `while` loop repeats while a condition is true. The form is:
```python
while number <= 100:
    number = number + 1
```
You must change something inside the loop, or it will run forever. A `for` loop over `range` cannot run forever in this way; a `while` loop can, so check the condition changes.
- `%` is the remainder operator: `number % 2 == 0` means "number divided by 2 leaves no remainder", which is how you test if a number is even.
- In COBOL this is like `PERFORM VARYING` for a `for` loop, and `PERFORM UNTIL` for a `while` loop.

**Example:** Save as `day06.py` and run it.
```python
total = 0
for number in range(1, 101):
    total = total + number
print("Sum 1 to 100:", total)

number = 1
while number <= 10:
    if number % 2 == 0:
        print("Even:", number)
    number = number + 1
```
The numbers 1 to 100 here are the exercise's own numbers, not illustrative choices. The sum 1 + 2 + ... + 100 is 5050. The `while` part only goes to 10, so it prints the even numbers 2, 4, 6, 8, 10.

**Expected output:**
```
Sum 1 to 100: 5050
Even: 2
Even: 4
Even: 6
Even: 8
Even: 10
```

**Exercise:**
1. Use a `for` loop with `range(1, 101)` to add the numbers 1 to 100. Print the total. The correct total is 5050 — if yours is different, your loop range is wrong.
2. In the same file, use a loop to print only the even numbers from 1 to 100. Use `% 2 == 0` to test each number. You should get 50 lines: 2, 4, 6, ... 100.
3. Do the even-numbers part once with a `for` loop and once with a `while` loop, so you can compare the two shapes.

**Check:** The program runs without error. The sum prints 5050. The even numbers print 2 through 100 with no odd numbers and no missing even numbers. You can explain what `range(1, 101)` includes and excludes, and why a `while` loop needs a line that changes the loop variable.

### Day 7 — Week 1 checkpoint

**Goal:** By end of day, you can combine variables, lists, dictionaries, `if`, and a loop in one small program, with no new topic. Pass = the checkpoint pass rule at the top of this file.

**Syntax:** No new syntax today. You are combining only what Days 1-6 taught: variables, f-strings, lists, dictionaries, `if` / `elif` / `else`, and `for` loops. If you need a syntax reminder, re-read that day's Syntax section — do not learn a new topic today.

**Example:** Save as `day07.py` and run it.
```python
accounts = [
    {"name": "Asha", "balance": 500},
    {"name": "Ben", "balance": 2500},
    {"name": "Cara", "balance": 800},
]
for account in accounts:
    if account["balance"] < 1000:
        print(f"{account['name']}: ${account['balance']}")
```
The names and balances here are illustrative: Asha $500, Ben $2500, Cara $800 are made-up teaching values. The program loops over each dictionary in the list, reads its `balance` by key, and prints it only when the balance is under 1000. Ben's $2500 is not under 1000, so Ben is not printed. Note the quotes inside the f-string: the outer string uses double quotes, the key inside uses single quotes — `f"{account['name']}"`.

**Expected output:**
```
Asha: $500
Cara: $800
```

**Exercise:**
1. Build a list of 3 accounts. Each account is a dictionary with keys `name` and `balance`. Use your own illustrative names and balances, but make sure at least one balance is under 1000 and at least one is 1000 or more, so you can tell the filter works.
2. Loop over the list with a `for` loop.
3. Inside the loop, use an `if` to print only the accounts whose balance is under 1000, in the form `Name: $Balance`.
4. Run it and check the printed accounts are exactly the ones under 1000 — no more, no fewer.

**Check:** The program runs without error. The printed accounts are exactly the ones with balance under 1000. You can explain each line in your own words, including what `account["balance"]` does and why the `if` is inside the loop, not outside it. This is the Week 1 checkpoint — use the checkpoint pass rule at the top of this file.

---

## Week 2 — Functions, Files, Errors (Days 8-14)
Goal: write reusable code, read/write files, handle errors like production code.

### Day 8 — Functions

**Goal:** By end of day, you can write a function that takes a value in, returns a value out, and call it from your main code.

**Syntax:**
- A function is a named block of code you can reuse. The form is:
```python
def add(a, b):
    return a + b
```
`def` starts the definition. `add` is the function's name. `(a, b)` lists its parameters — the values it needs to be given when it is called. The body is indented. `return` sends a value back to the caller and ends the function.
- To call a function, write its name with values in brackets: `add(2, 3)` returns 5. The values you pass are called arguments.
- A function that does not `return` anything gives back a special value called `None`. If you print the result of such a function you will see `None` — that usually means you forgot the `return`.
- In COBOL this is like a paragraph or subprogram you PERFORM: you pass values in, it does the work, and it returns a result.

**Example:** Save as `day08.py` and run it.
```python
def calculate_tax(price):
    return price * 0.13

def format_money(amount):
    return f"${amount:.2f}"

price = 100
tax = calculate_tax(price)
total = price + tax
print("Tax:", format_money(tax))
print("Total:", format_money(total))
```
The numbers here are illustrative: price $100 is a made-up teaching price, and 13% is the Ontario HST rate from Day 2. Tax is $100 × 0.13 = $13.00. Total is $100 + $13.00 = $113.00. `format_money` takes a number and returns it as text with a dollar sign and 2 decimals.

**Expected output:**
```
Tax: $13.00
Total: $113.00
```

**Exercise:**
1. Write a function `calculate_tax(price)` that returns the price multiplied by 0.13 (13% HST).
2. Write a function `format_money(amount)` that returns the amount as text in the form `$113.00` (dollar sign, 2 decimal places).
3. In your main code, set a price (illustrative: $100), call `calculate_tax` to get the tax, add it to the price to get the total, and print both using `format_money`.
4. Test with a second price (illustrative: $50 — tax should be $6.50, total $56.50) and check the printed values match.

**Check:** The program runs without error. For price $100 it prints Tax: $13.00 and Total: $113.00. For price $50 it prints Tax: $6.50 and Total: $56.50. You can explain what a parameter is, what `return` does, and what happens if you forget `return`.

### Day 9 — Scope + default args

**Goal:** By end of day, you can explain what a local variable is, and write a function with a default argument that works when the caller does not pass that value.

**Syntax:**
- A variable created inside a function is local: it exists only inside that function. A variable created outside any function is global: it can be read from anywhere, but changing it from inside a function needs care — do not do that today. If you try to use a local variable outside its function, Python gives a `NameError`.
- A default argument gives a parameter a value to use when the caller does not pass one. The form is `def greet(name="Guest"):` — if you call `greet()` with no argument, `name` is `"Guest"`. If you call `greet("Charan")`, `name` is `"Charan"`.
- Parameters with defaults must come after parameters without defaults. `def greet(name="Guest", age):` is an error; `def greet(age, name="Guest"):` is correct.

**Example:** Save as `day09.py` and run it.
```python
def greet(name="Guest"):
    return f"Hello, {name}"

print(greet())
print(greet("Charan"))
```
"Guest" here is an illustrative default name, used only to show what happens when no argument is passed. The first call passes nothing, so the default is used. The second call passes "Charan", so the default is ignored.

**Expected output:**
```
Hello, Guest
Hello, Charan
```

**Exercise:**
1. Write a function with a default argument, for example `def greet(name="Guest"):` that returns `f"Hello, {name}"`.
2. Call it once with no argument and print the result. The expected result is `Hello, Guest`.
3. Call it once with an argument (your own name) and print the result. The expected result is `Hello, <your name>`.
4. Inside the function, create a local variable (for example a greeting word) and try to print it outside the function. You should get a `NameError`. That error is the point — it proves the variable is local. Remove that failing line afterwards so the file runs cleanly.

**Check:** The program runs without error after you remove the failing line. The no-argument call prints `Hello, Guest` and the with-argument call prints your name. You can explain, in your own words, what "local" means and what a default argument does when the caller passes nothing.

### Day 10 — String methods

**Goal:** By end of day, you can clean messy text with string methods: remove spaces, change case, and remove dashes.

**Syntax:**
- A method is an action that belongs to a value. For a string, you write it as `text.method()`. Methods do not change the original string — they return a new string. You must store the result: `clean = messy.strip()`. If you just write `messy.strip()` on its own line, the cleaned result is thrown away.
- `.strip()` removes spaces (and tabs/newlines) from both ends of a string, not from the middle. `"  ABC123 ".strip()` gives `"ABC123"`.
- `.upper()` makes all letters upper-case. `.lower()` makes them lower-case.
- `.replace("-", "")` replaces every dash with nothing, which removes the dashes. The first argument is what to find, the second is what to put in its place. An empty second argument means "delete it".
- You can chain methods: `"  abc-123 ".strip().upper().replace("-", "")` does all three steps in order, left to right.

**Example:** Save as `day10.py` and run it.
```python
code = "  abc-123 "
clean = code.strip().upper().replace("-", "")
print(f"Before: '{code}'")
print(f"After: '{clean}'")
```
The code "abc-123" here is illustrative — a made-up messy code. `strip()` removes the spaces at both ends, `upper()` turns `abc` into `ABC`, and `replace("-", "")` removes the dash, leaving `ABC123`.

**Expected output:**
```
Before: '  abc-123 '
After: 'ABC123'
```
The single quotes in the output are part of the f-string, so you can see the spaces in the "Before" line.

**Exercise:**
1. Make a list of 5 messy codes, for example illustrative codes like `"  abc-123 "`, `"def 456"`, `" GHI-789 "`, `"jkl-012"`, `" mno345 "`. Use your own, but make each one messy in a different way.
2. For each code, clean it: strip spaces from both ends, make it upper-case, and remove any dashes.
3. Print each cleaned code on its own line.
4. Check: none of the printed codes should have a space, a lower-case letter, or a dash in it.

**Check:** The program runs without error. All 5 printed codes are upper-case, with no spaces and no dashes. You can explain why you must store the result of a method (for example `clean = code.strip()`), and what happens if you do not.

### Day 11 — Files: read

**Goal:** By end of day, you can create a text file, read it back line by line, and print each line with its line number.

**Syntax:**
- `open("jobs.txt")` opens a file for reading. It gives you a file object. Always close it when you are done, or use a `with` block, which closes it for you:
```python
with open("jobs.txt") as f:
    for line in f:
        print(line)
```
`with ... as f:` means "open the file, call it `f` inside this block, and close it when the block ends". The `with` block is the safe habit — use it for every file from now on.
- Reading a file gives you one line at a time, and each line still has its newline character (`\n`) at the end. `line.strip()` removes that newline (and any spaces) so the printed line does not have a blank line after it.
- `enumerate(...)` counts items as you loop. `for number, line in enumerate(f, start=1):` gives you `number` = 1, 2, 3, ... and `line` = each line in turn. `start=1` means counting starts at 1, not 0.
- The file must be in the same folder as your program, or you must give the full path. If Python cannot find the file, you get a `FileNotFoundError` — that is Day 13's topic.

**Example:** First create `jobs.txt` in the same folder as your program, with these 5 lines:
```
PAYROLL
BILLING
REPORTS
BACKUP
CLEANUP
```
Then save this as `day11.py` and run it.
```python
with open("jobs.txt") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")
```
The job names here are illustrative batch-job names. `enumerate` counts the lines from 1. `line.strip()` removes the newline at the end of each line.

**Expected output:**
```
1: PAYROLL
2: BILLING
3: REPORTS
4: BACKUP
5: CLEANUP
```

**Exercise:**
1. Create a file called `jobs.txt` with 5 lines in it. Use your own job names, one per line.
2. Write a program that opens `jobs.txt` with a `with` block, reads it line by line, and prints each line with its line number, in the form `1: PAYROLL`.
3. Run it and check the numbers go 1 to 5 in order, and each line shows the right job name with no blank lines between them.
4. If you see a blank line after each job, you forgot `.strip()` — add it and re-run.

**Check:** The program runs without error. It prints 5 lines, numbered 1 to 5, each with the correct job name and no extra blank lines. You can explain what the `with` block does and why, and what `enumerate(..., start=1)` does.

### Day 12 — Files: write + CSV

**Goal:** By end of day, you can read a CSV file with the `csv` module, pick out rows that meet a condition, and write them to a new CSV file.

**Syntax:**
- CSV means comma-separated values: a text file where each line is a row and commas separate the columns. Example: `Asha,500` means name Asha, balance 500.
- `import csv` loads Python's built-in CSV helper. `csv.DictReader(f)` reads a CSV file and gives you each row as a dictionary, using the first line as the keys. So if the first line is `name,balance`, each row is a dictionary like `{"name": "Asha", "balance": "500"}`.
- Note: values from a CSV are always text (strings), even numbers. `"500"` is text, not a number. To compare it as a number, convert it: `int(row["balance"])` or `float(row["balance"])`.
- To write a CSV, use `csv.DictWriter`. You must tell it the column names first, write the header, then write each row:
```python
with open("out.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "balance"])
    writer.writeheader()
    writer.writerow({"name": "Asha", "balance": 500})
```
`"w"` means write mode — it creates the file or replaces it if it exists. `newline=""` stops Python adding extra blank lines on Windows.

**Example:** First create `accounts.csv` in the same folder, with these lines:
```
name,balance
Asha,500
Ben,-200
Cara,-50
Dan,1200
```
Then save this as `day12.py` and run it.
```python
import csv

with open("accounts.csv") as f:
    reader = csv.DictReader(f)
    rows = [row for row in reader if int(row["balance"]) < 0]

with open("negative.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "balance"])
    writer.writeheader()
    writer.writerows(rows)

print("Wrote", len(rows), "rows to negative.csv")
```
The names and balances here are illustrative: Asha $500, Ben -$200, Cara -$50, Dan $1200 are made-up teaching values. Only Ben and Cara have a balance under 0, so only those two rows are written out. The `rows = [...]` line is a list comprehension — Day 16 covers it properly; for today, read it as "keep each row where the balance is under 0".

**Expected output:**
```
Wrote 2 rows to negative.csv
```
And the file `negative.csv` should contain:
```
name,balance
Ben,-200
Cara,-50
```

**Exercise:**
1. Create a CSV file of accounts with a header `name,balance` and at least 4 rows. Use your own illustrative names and balances, and make sure at least one balance is negative and at least one is positive.
2. Write a program that reads the CSV with `csv.DictReader`, keeps only the rows where the balance is negative, and writes those rows to a new CSV file with `csv.DictWriter` (header first, then the rows).
3. Run it, then open the new CSV file in VS Code and check it has the header and exactly the negative-balance rows — no positive rows, no missing negative rows.

**Check:** The program runs without error. The new CSV file has the header and exactly the negative-balance rows from your input. You can explain why the balance from the CSV had to be converted with `int(...)` before comparing it to 0, and what `"w"` and `newline=""` do.

### Day 13 — try / except

**Goal:** By end of day, you can handle errors gracefully: print a friendly message instead of crashing when a file is missing, and convert bad user input safely.

**Syntax:**
- `try` / `except` lets you attempt something that might fail, and say what to do if it fails:
```python
try:
    number = int("x")
except ValueError:
    print("That is not a number")
```
Python runs the `try` block. If it raises an error, Python jumps to the matching `except` block instead of crashing. `ValueError` is the error type for a value that is the wrong kind, like `int("x")`. `FileNotFoundError` is the error type for a missing file.
- The `except` must name the right error type, or a close enough one. `except ValueError:` will not catch a `FileNotFoundError`. You can list more than one `except` block, one for each error type you expect.
- In COBOL this is like checking a file status code after a READ instead of letting the program abend — you check, and you handle it.

**Example:** Save as `day13.py` and run it twice: once when `missing.txt` does not exist, and once after you create it.
```python
try:
    with open("missing.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found: missing.txt")

try:
    number = int(input("Type a number: "))
    print("You typed:", number)
except ValueError:
    print("That is not a number. Please type digits only.")
```
The filename `missing.txt` here is illustrative — it is a file that does not exist, used to show the friendly message. For the second part, type `42` the first time (illustrative — expect `You typed: 42`), and type `abc` the second time (illustrative — expect the friendly message, not a crash).

**Expected output:** (file missing, input `abc`)
```
File not found: missing.txt
That is not a number. Please type digits only.
```

**Exercise:**
1. Write a program that tries to open a file that may not exist (use a name like `no-such-file.txt`). If it is missing, print a friendly message instead of crashing, in the form `File not found: <name>`.
2. In the same program, ask the user to type a number, convert it with `int(...)` inside a `try` block, and if the user types text that is not a number, print a friendly message instead of crashing.
3. Test both parts: run once with the file missing and a non-number input, and once with the file present and a real number input. The first run must not crash; the second run must show the file contents and the number.

**Check:** The program runs without error in both tests. With a missing file it prints the friendly message and keeps going. With a non-number input it prints the friendly message and keeps going. You can explain what `try` does, what `except` does, and why the error type in the `except` line matters.

### Day 14 — Week 2 checkpoint

**Goal:** By end of day, you can combine functions, files, and error handling in one program: refactor your Day 7 program into functions, read accounts from a CSV, and handle a missing file. Pass = the checkpoint pass rule at the top of this file. Commit to GitHub (personal laptop only — never from work laptop).

**Syntax:** No new syntax today. You are combining Days 8-13: functions, `csv.DictReader`, `try` / `except`, and the Day 7 list-of-dicts program. If you need a reminder, re-read that day's Syntax section.

**Example:** First create `accounts.csv` in the same folder, with these lines:
```
name,balance
Asha,500
Ben,2500
Cara,800
```
Then save this as `day14.py` and run it.
```python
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
print_low_balance(accounts)
```
The names and balances here are illustrative: Asha $500, Ben $2500, Cara $800 are the Day 7 teaching values, now read from a CSV instead of written in the code. `load_accounts` returns a list of dictionaries, or an empty list if the file is missing. `print_low_balance` is the Day 7 loop, moved into a function.

**Expected output:**
```
Asha: $500
Cara: $800
```
If you run it with a missing file (change the filename to one that does not exist), the expected output is `File not found: <that name>` and nothing else — no crash.

**Exercise:**
1. Take your Day 7 program (3 accounts as dictionaries, loop, print only balance under 1000).
2. Move the printing loop into a function, for example `print_low_balance(accounts)`.
3. Add a function that loads the accounts from a CSV file with `csv.DictReader`, for example `load_accounts(filename)`. The CSV must have a header `name,balance`.
4. Wrap the file-open in a `try` / `except FileNotFoundError` so a missing file prints a friendly message and the program does not crash.
5. Run it with the CSV present, and again with a missing filename, and check both outputs. Then commit the file to GitHub from your personal laptop only.

**Check:** The program runs without error in both tests. With the CSV present it prints exactly the accounts under 1000. With a missing file it prints the friendly message and does not crash. You can explain each line, including what each function returns and why the file code is inside a function. This is the Week 2 checkpoint — use the checkpoint pass rule at the top of this file.

---

## Week 3 — Data Structures, Modules, Testing (Days 15-21)
Goal: think in Python data structures, use libraries, test your code.

### Day 15 — Tuples + sets

**Goal:** By end of day, you can tell a tuple from a set, use a set to remove duplicates, and explain why a set works for that job.

**Syntax:**
- A tuple is an ordered group that cannot be changed after you make it. It uses round brackets: `point = (10, 20)`. You read items by position like a list — `point[0]` is 10 — but you cannot add, remove, or change items. Use a tuple when the values belong together and must not change, for example a pair of coordinates.
- A set is an unordered group with no duplicates. It uses curly braces: `codes = {"A", "B", "A"}`. Python keeps only one copy of each value, so this set has 2 items, not 3. A set has no order and no positions — you cannot write `codes[0]`.
- To remove duplicates from a list, turn it into a set and back into a list: `unique = list(set(job_list))`. The result has each value once, but the order may change, because a set does not keep order.
- `len(...)` works on tuples, sets, lists, and dictionaries alike — it counts the items.

**Example:** Save as `day15.py` and run it.
```python
job_codes = ["JOB1", "JOB2", "JOB1", "JOB3", "JOB2", "JOB1"]
print("List:", job_codes, "count:", len(job_codes))
unique = set(job_codes)
print("Set:", unique, "count:", len(unique))
print("Back to list:", sorted(unique))
```
The job codes here are illustrative made-up codes. The list has 6 items with repeats. The set keeps one of each: JOB1, JOB2, JOB3 — 3 items. `sorted(...)` is used only to print them in a stable order, because a set on its own has no guaranteed order.

**Expected output:** (the set line may list the codes in a different order — that is normal for a set; the count must be 3)
```
List: ['JOB1', 'JOB2', 'JOB1', 'JOB3', 'JOB2', 'JOB1'] count: 6
Set: {'JOB1', 'JOB2', 'JOB3'} count: 3
Back to list: ['JOB1', 'JOB2', 'JOB3']
```

**Exercise:**
1. Make a list of 10 job codes with some duplicates in it (for example illustrative codes JOB1 to JOB4 repeated, so the list has 10 items but only 4 different codes).
2. Turn the list into a set and print the set and its count. The count must be the number of different codes, not 10.
3. Turn the set back into a list and print it.
4. Write down, in your own words, why a set removes duplicates: because a set, by definition, keeps only one copy of each value. Also write down one thing a set cannot do that a list can: keep order, or let you read an item by position.

**Check:** The program runs without error. The set count equals the number of different codes in your list. You can explain the difference between a tuple (ordered, cannot change), a set (no duplicates, no order), and a list (ordered, can change).

### Day 16 — List comprehensions

**Goal:** By end of day, you can write a list comprehension: a one-line way to build a new list from an old one, with a filter.

**Syntax:**
- A list comprehension builds a new list in one line. The form is:
```python
doubled = [x * 2 for x in numbers if x > 1000]
```
Read it from the middle outwards: "for each `x` in `numbers`, keep it only if `x > 1000`, and put `x * 2` in the new list". The `if` part is optional — without it, every item is kept.
- This is the same as a `for` loop with an `if` and an `append`, written shorter:
```python
doubled = []
for x in numbers:
    if x > 1000:
        doubled.append(x * 2)
```
Use the comprehension when the job is short and clear. Use the loop when the job is long or has several steps — a comprehension that is hard to read is worse than a loop.
- The new list is a different list from the old one. The old list is not changed.

**Example:** Save as `day16.py` and run it.
```python
balances = [500, 2500, 800, 3000, 200]
big_doubled = [balance * 2 for balance in balances if balance > 1000]
print("All balances:", balances)
print("Over 1000, doubled:", big_doubled)
```
The balances here are illustrative: $500, $2500, $800, $3000, $200 are made-up teaching values. Only $2500 and $3000 are over 1000, so only those two are doubled: $5000 and $6000.

**Expected output:**
```
All balances: [500, 2500, 800, 3000, 200]
Over 1000, doubled: [5000, 6000]
```

**Exercise:**
1. Start with a list of balances (use your own illustrative balances, at least 5 of them, with some over 1000 and some under).
2. Write a list comprehension that makes a new list of only the balances over 1000, doubled.
3. Print both lists: the original and the new one. Check the original list is unchanged, and the new list has exactly the over-1000 balances, each doubled.
4. Write the same job as a `for` loop with an `if` and `append`, print that result too, and check both ways give the same new list.

**Check:** The program runs without error. The new list has exactly the over-1000 balances from your input, each doubled, and the original list is unchanged. You can explain, in your own words, what each part of the comprehension does — the output part, the `for` part, and the `if` part.

### Day 17 — Modules + pip

**Goal:** By end of day, you can import a module, use dates from the `datetime` module, and install a package with `pip`.

**Syntax:**
- A module is a file of ready-made code you can use. `import datetime` loads the `datetime` module. You then use its pieces with a dot: `datetime.date.today()` gives today's date.
- `datetime.date.today()` returns a date object. `date + datetime.timedelta(days=30)` adds 30 days to it. `timedelta` means "a length of time" — here, 30 days.
- `.strftime("%Y-%m-%d")` formats a date as text. `%Y` is the 4-digit year, `%m` is the 2-digit month, `%d` is the 2-digit day. So a date in December 2026 formats as `2026-12-07` (illustrative date — the actual date will be the day you run it).
- `pip` installs packages other people wrote. The command is run in the terminal, not in Python: `pip install requests`. Day 0 already installed `requests` and `pytest` — today you check that works and use `requests` for the first time in Day 22.

**Example:** Save as `day17.py` and run it.
```python
import datetime

today = datetime.date.today()
future = today + datetime.timedelta(days=30)
print("Today:", today.strftime("%Y-%m-%d"))
print("In 30 days:", future.strftime("%Y-%m-%d"))
```
There are no fixed teaching numbers here: the dates depend on the day you run the program. The `30` is the exercise's own number — add 30 days to today. If today were Dec 7, 2026 (illustrative), the second line would be Jan 6, 2027.

**Expected output:** (your dates will differ — the format must match)
```
Today: 2026-12-07
In 30 days: 2027-01-06
```
The example dates above assume the program was run on Dec 7, 2026. On the day you run it, the first date must be that day's date, and the second must be exactly 30 days later, both in YYYY-MM-DD form.

**Exercise:**
1. Write a program that imports `datetime`, prints today's date formatted as YYYY-MM-DD, adds 30 days, and prints that future date in the same format.
2. In the terminal, run `pip install requests` (if Day 0 already installed it, pip will say it is already satisfied — that is a pass, not an error).
3. In Python, run `import requests` and `print(requests.__version__)` in a short test file, and check it prints a version number without an error. If it gives `ModuleNotFoundError`, the install did not work — re-run the pip command and check you are in the right venv.

**Check:** The program runs without error. Today's date prints in YYYY-MM-DD form, and the second date is exactly 30 days later. `import requests` works and prints a version number. You can explain what `import` does, what `timedelta(days=30)` does, and what `%Y-%m-%d` means.

### Day 18 — JSON

**Goal:** By end of day, you can read JSON data from a file into Python values, print fields from it, and write a Python dictionary back to a JSON file.

**Syntax:**
- JSON (JavaScript Object Notation) is a text format for data. It looks like Python, but with two differences you must know: JSON uses `true` / `false` / `null` where Python uses `True` / `False` / `None`, and JSON text always uses double quotes, never single quotes.
- `import json` loads Python's JSON helper. `json.load(f)` reads JSON from an open file and turns it into Python values — a JSON object becomes a Python dictionary, a JSON array becomes a Python list. `json.loads(text)` does the same from a text string (the `s` means "string").
- `json.dump(data, f, indent=2)` writes Python values to an open file as JSON. `indent=2` makes the file readable, with 2 spaces of indentation. Without it, the whole JSON is on one line.
- A JSON file of employees usually looks like a list of objects: `[{"name": "Asha", "dept": "Mainframe"}, ...]`. After `json.load`, you loop over the list and read each dictionary by key, exactly as in Day 4.

**Example:** First create `employees.json` in the same folder, with this content:
```json
[
  {"name": "Asha", "dept": "Mainframe"},
  {"name": "Ben", "dept": "Payments"},
  {"name": "Cara", "dept": "Testing"}
]
```
Then save this as `day18.py` and run it.
```python
import json

with open("employees.json") as f:
    employees = json.load(f)

for emp in employees:
    print(f"{emp['name']} — {emp['dept']}")

new_emp = {"name": "Dan", "dept": "Support"}
with open("one_employee.json", "w") as f:
    json.dump(new_emp, f, indent=2)
print("Wrote one_employee.json")
```
The names and departments here are illustrative made-up teaching values. The program reads 3 employees, prints each name and department, then writes one new employee dictionary to a new JSON file.

**Expected output:**
```
Asha — Mainframe
Ben — Payments
Cara — Testing
Wrote one_employee.json
```
And `one_employee.json` should contain:
```json
{
  "name": "Dan",
  "dept": "Support"
}
```

**Exercise:**
1. Create a JSON file with 3 employees. Each employee is an object with keys `name` and `dept`. Use your own illustrative names and departments.
2. Write a program that reads the file with `json.load`, loops over the employees, and prints each name and department in the form `Asha — Mainframe`.
3. In the same program, write a dictionary (one employee) back to a new JSON file with `json.dump` and `indent=2`.
4. Open the new JSON file in VS Code and check it is valid JSON with double quotes, and that it holds the employee you wrote.

**Check:** The program runs without error. It prints all 3 employees with the right name and department. The new JSON file opens correctly and holds the employee you wrote. You can explain the difference between `json.load` (from a file) and `json.loads` (from a string), and why JSON uses double quotes.

### Day 19 — Classes (intro)

**Goal:** By end of day, you can write a class that models a real thing, create objects from it, and use its methods to change its state.

**Syntax:**
- A class is a blueprint for a kind of thing. An object is one thing made from that blueprint. The form is:
```python
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
```
`class Account:` names the blueprint. `__init__` is a special method that runs when you create a new object — it sets the object up. `self` means "this object". `self.name = name` stores the given name on this object, so the object remembers it.
- To create an object, call the class like a function: `account = Account("Asha", 500)`. That runs `__init__` with `name="Asha"` and `balance=500`.
- A method is a function inside a class. It always takes `self` as its first parameter:
```python
    def deposit(self, amount):
        self.balance = self.balance + amount
```
To use it, write `account.deposit(100)`. Python fills in `self` for you — you do not pass it yourself.
- In COBOL terms, a class is like a record layout plus the paragraphs that work on that record, kept together. The object is one record with its own values.

**Example:** Save as `day19.py` and run it.
```python
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Not enough money")

account = Account("Asha", 500)
account.deposit(200)
print(f"{account.name}: ${account.balance}")
account.withdraw(100)
print(f"{account.name}: ${account.balance}")
account.withdraw(1000)
print(f"{account.name}: ${account.balance}")
```
The numbers here are illustrative: Asha starts with $500 (made-up teaching balance), deposits $200 (balance $700), withdraws $100 (balance $600), then tries to withdraw $1000, which is more than $600, so the withdrawal is refused and the balance stays $600.

**Expected output:**
```
Asha: $700
Asha: $600
Not enough money
Asha: $600
```

**Exercise:**
1. Write an `Account` class with `__init__(self, name, balance)` that stores the name and balance on `self`.
2. Add a `deposit(self, amount)` method that adds the amount to the balance.
3. Add a `withdraw(self, amount)` method that subtracts the amount only if there is enough money, and otherwise prints a message and leaves the balance unchanged (no overdraft).
4. Create one account (illustrative: name "Asha", starting balance $500), deposit $200, withdraw $100, then try to withdraw more than the balance. Print the balance after each step and check it matches: $700, then $600, then still $600 after the refused withdrawal.

**Check:** The program runs without error. The balance is $700 after the deposit, $600 after the first withdrawal, and still $600 after the refused withdrawal. You can explain what `self` is, what `__init__` does, and why the refused withdrawal does not change the balance.

### Day 20 — Classes (methods)

**Goal:** By end of day, you can add a method that returns a formatted string, and use two objects of the same class independently.

**Syntax:**
- A method can return a value, just like a function. The form is:
```python
    def statement(self):
        return f"{self.name}: ${self.balance}"
```
`return` sends the string back to the caller. The caller can print it, store it, or use it in another expression. A method that prints is different from a method that returns: the one that returns is more useful, because the caller decides what to do with the result.
- Two objects made from the same class are independent. Changing one does not change the other. Each object has its own `self.name` and `self.balance`.
- You already know `__init__`, `deposit`, and `withdraw` from Day 19. Today you add one more method to the same class — you do not start a new class.

**Example:** Save as `day20.py` and run it. This is the Day 19 class with a `statement` method added.
```python
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
        else:
            print("Not enough money")

    def statement(self):
        return f"{self.name}: ${self.balance}"

asha = Account("Asha", 500)
ben = Account("Ben", 1000)
asha.deposit(200)
ben.withdraw(100)
print(asha.statement())
print(ben.statement())
```
The numbers here are illustrative: Asha starts at $500 and deposits $200, so her statement is $700. Ben starts at $1000 and withdraws $100, so his statement is $900. The two accounts do not affect each other.

**Expected output:**
```
Asha: $700
Ben: $900
```

**Exercise:**
1. Take your Day 19 `Account` class and add a `statement(self)` method that returns a formatted string in the form `Asha: $700` (name, colon, space, dollar sign, balance).
2. Create 2 accounts with your own illustrative names and starting balances.
3. Deposit into one and withdraw from the other, then print both statements with `print(account.statement())`.
4. Check: each statement shows that account's own balance, and changing one account did not change the other.

**Check:** The program runs without error. Both statements print the correct name and balance for their own account. You can explain the difference between a method that prints and a method that returns, and why two objects from one class stay independent.

### Day 21 — Week 3 checkpoint + pytest

**Goal:** By end of day, you can write 3 pytest tests for your `Account` class, run them with `pytest`, and fix failures until they pass. Pass = the checkpoint pass rule at the top of this file.

**Syntax:**
- A test is a function that checks your code does what you expect. The form is:
```python
def test_deposit():
    account = Account("Asha", 500)
    account.deposit(200)
    assert account.balance == 700
```
`assert` means "this must be true, or fail". If the value after `assert` is true, the test passes silently. If it is false, pytest reports a failure and shows you the values.
- Test functions must start with `test_` or pytest will not find them. Test files should be named `test_....py`, for example `test_account.py`.
- To run the tests, type `pytest` in the terminal, in the folder with the test file. `pytest` finds the test files, runs each test function, and prints a summary like `3 passed`.
- A test must create its own fresh object. Do not share one account between tests — if one test changes the balance, the next test would start from the wrong balance.

**Example:** Save the `Account` class from Day 20 in a file called `account.py`. Then save this as `test_account.py` in the same folder and run `pytest` in the terminal.
```python
from account import Account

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
```
The numbers here are illustrative, from the Day 19 teaching values: Asha starts at $500. Deposit $200 gives $700. Withdraw $100 gives $400. Withdrawing $1000 is refused, so the balance stays $500.

**Expected output:**
```
3 passed
```
pytest prints more detail around that line (the file name, a row of dots, the time taken). The key line is `3 passed` — if you see `1 failed`, read the failure: pytest shows the line that failed and the two values that did not match.

**Exercise:**
1. Put your `Account` class from Day 20 in a file called `account.py`.
2. Write a test file called `test_account.py` with 3 tests: one for `deposit`, one for `withdraw`, and one that checks a withdrawal bigger than the balance leaves the balance unchanged.
3. Run `pytest` in the terminal. If a test fails, read the failure message, fix the code (or the test, if the test's expected number is wrong), and run `pytest` again.
4. Keep going until the summary says `3 passed`.

**Check:** `pytest` reports `3 passed` and no failures. Each test creates its own fresh account. You can explain what `assert` does, why test functions must start with `test_`, and what you fixed if a test failed. This is the Week 3 checkpoint — use the checkpoint pass rule at the top of this file.

---

## Week 4 — Real-World Python (Days 22-30)
Goal: APIs, data handling, and a finished project you can show.

### Day 22 — requests API

**Goal:** By end of day, you can call a real public API with the `requests` library, read fields from the JSON it returns, and handle a bad status code without crashing.

**Syntax:**
- An API is a web address that returns data instead of a web page. `requests.get(url)` sends a request to that address and returns a response object.
- `response.status_code` is a number that says what happened: 200 means success, 404 means not found, 500 means the server had an error. Always check the status code before you trust the data.
- `response.json()` turns the response body from JSON text into Python values (a dictionary or a list), exactly as `json.load` does for a file.
- `requests` is not built into Python — it is a package you installed with `pip install requests` on Day 0 / Day 17. If `import requests` gives `ModuleNotFoundError`, you are not in the right venv, or the install did not work.

**Example:** Save as `day22.py` and run it. It needs internet access — if you are offline, it will fail with a connection error, which is not a code error.
```python
import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
print("Status:", response.status_code)
if response.status_code == 200:
    user = response.json()
    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])
else:
    print("Request failed")
```
The URL here is the JSONPlaceholder test API — a free public test service, used only for teaching. User 1 in that service is named "Leanne Graham", with email "Sincere@april.biz", and city "Gwenborough". Those are the service's own fixed test values, not illustrative numbers you chose. The `if` checks the status code is 200 before reading the data.

**Expected output:**
```
Status: 200
Name: Leanne Graham
Email: Sincere@april.biz
City: Gwenborough
```
If the status is not 200, the expected output is `Status: <that number>` followed by `Request failed`. If you get a connection error instead, check your internet connection and that you are in the right venv.

**Exercise:**
1. Write a program that calls the JSONPlaceholder API for one user: `https://jsonplaceholder.typicode.com/users/1`.
2. Print the status code first.
3. If the status code is 200, print 3 fields from the returned JSON: the user's name, email, and city (the city is inside the `address` dictionary, so read it as `user["address"]["city"]`).
4. If the status code is not 200, print `Request failed` instead of trying to read the data.
5. Test the failure path too: change the URL to `https://jsonplaceholder.typicode.com/users/9999` (an illustrative bad id that does not exist) and check you get a 404 status and the `Request failed` line, not a crash.

**Check:** The program runs without error. For user 1 it prints Status: 200 and the 3 correct fields. For the bad id it prints the failure line and does not crash. You can explain what a status code is, why you check it before calling `.json()`, and what `.json()` returns.

### Day 23 — Datetime + sorting

**Goal:** By end of day, you can sort a list of jobs by their date, print the earliest first, and calculate the number of days between two dates.

**Syntax:**
- `sorted(list, key=...)` returns a new sorted list and leaves the original unchanged. `list.sort()` sorts the list in place and returns nothing — do not confuse the two.
- `key=` tells Python what to sort by. For a list of dictionaries with a `"date"` key, write `key=lambda j: j["date"]`. A `lambda` is a small one-line function with no name: `lambda j: j["date"]` means "given a job `j`, use its date". You will meet lambdas again in later work; for today, treat that whole `key=lambda j: j["date"]` as the fixed pattern for sorting dictionaries by a field.
- Dates in this exercise are written as text in YYYY-MM-DD form, for example `"2026-12-07"`. Text dates in this form sort correctly as text, because year comes first, then month, then day. That is why the YYYY-MM-DD format matters.
- To calculate days between two real dates, turn the text into a date with `datetime.date.fromisoformat("2026-12-07")`, subtract one from the other, and read `.days` from the result.

**Example:** Save as `day23.py` and run it.
```python
import datetime

jobs = [
    {"name": "REPORTS", "date": "2026-12-10"},
    {"name": "PAYROLL", "date": "2026-12-07"},
    {"name": "BACKUP", "date": "2026-12-09"},
]
ordered = sorted(jobs, key=lambda j: j["date"])
for job in ordered:
    print(f"{job['date']}: {job['name']}")

start = datetime.date.fromisoformat("2026-12-07")
end = datetime.date.fromisoformat("2026-12-10")
print("Days between:", (end - start).days)
```
The job names and dates here are illustrative: PAYROLL Dec 7, BACKUP Dec 9, REPORTS Dec 10, 2026 are made-up teaching dates. Sorted by date, the order is PAYROLL, BACKUP, REPORTS. Dec 10 minus Dec 7 is 3 days.

**Expected output:**
```
2026-12-07: PAYROLL
2026-12-09: BACKUP
2026-12-10: REPORTS
Days between: 3
```

**Exercise:**
1. Make a list of 5 jobs. Each job is a dictionary with keys `name` and `date`, where the date is text in YYYY-MM-DD form. Use your own illustrative dates, out of order.
2. Sort the list by date with `sorted(jobs, key=lambda j: j["date"])` and print each job in the form `2026-12-07: PAYROLL`, earliest first.
3. Pick two of the dates, turn them into real dates with `datetime.date.fromisoformat(...)`, subtract them, and print the number of days between them with `.days`.
4. Check: the printed jobs are in date order, and the days-between number matches a count you can do by hand.

**Check:** The program runs without error. The 5 jobs print in date order, earliest first. The days-between number is correct. You can explain what `key=lambda j: j["date"]` does, and why YYYY-MM-DD text sorts correctly while DD-MM-YYYY text would not.

### Day 24 — Regex (basics)

**Goal:** By end of day, you can use a regular expression to find all job IDs that match a pattern in log lines.

**Syntax:**
- A regular expression (regex) is a pattern that describes text. `re.findall(pattern, text)` returns a list of every part of the text that matches the pattern.
- In a pattern, `\d` means "one digit (0-9)". `\d+` means "one or more digits in a row". A plain letter or dash in the pattern means exactly that character. So the pattern `r"JOB-\d+"` means the letters JOB, then a dash, then one or more digits.
- The `r` before the opening quote makes it a raw string: `r"JOB-\d+"`. Without the `r`, Python would treat `\d` as an escape sequence. Always write regex patterns as raw strings — it is the standard habit.
- `import re` loads Python's regex module. `re.findall` returns a list. If nothing matches, it returns an empty list `[]`, not an error.

**Example:** Save as `day24.py` and run it.
```python
import re

lines = [
    "2026-12-07 JOB-123 started",
    "2026-12-07 JOB-4567 failed",
    "No job here",
    "2026-12-07 JOB-89 finished",
]
for line in lines:
    found = re.findall(r"JOB-\d+", line)
    print(line, "->", found)
```
The log lines and job IDs here are illustrative made-up log lines. JOB-123 has 3 digits, JOB-4567 has 4, JOB-89 has 2 — the pattern `\d+` matches any number of digits, so all three are found. The third line has no job ID, so it finds nothing.

**Expected output:**
```
2026-12-07 JOB-123 started -> ['JOB-123']
2026-12-07 JOB-4567 failed -> ['JOB-4567']
No job here -> []
2026-12-07 JOB-89 finished -> ['JOB-89']
```

**Exercise:**
1. Make a list of 5 log lines. Use your own illustrative lines, but make sure at least 3 of them contain a job ID in the form `JOB-123` (the letters JOB, a dash, then digits), and at least 1 contains no job ID at all.
2. For each line, use `re.findall(r"JOB-\d+", line)` to extract the job IDs and print them.
3. Check: every job ID in your lines is found, with the right number of digits, and the line with no job ID gives an empty list `[]`.

**Check:** The program runs without error. All job IDs in your lines are extracted exactly, and the line with no ID gives `[]`. You can explain, in your own words, what `\d` means, what `+` means after it, and why the pattern is written as a raw string with `r`.

### Day 25 — Logging + argparse

**Goal:** By end of day, you can add logging to a program so it records what it did, and accept a filename from the command line with `--file`.

**Syntax:**
- Logging records messages while a program runs. `import logging`, then `logging.basicConfig(level=logging.INFO)` turns it on. `logging.info("started")` writes an INFO message. `logging.warning(...)` and `logging.error(...)` are for more serious messages. Unlike `print`, logging messages have a level, a time, and a source — in production you keep the logs and you do not keep every `print`.
- `argparse` reads command-line arguments. The form is:
```python
import argparse
parser = argparse.ArgumentParser()
parser.add_argument("--file", required=True)
args = parser.parse_args()
print(args.file)
```
`--file` is the name of the argument. `required=True` means the program will not run without it. `args.file` is the value the user typed after `--file`. You run the program as `python day25.py --file accounts.csv`.
- In COBOL terms, this is like passing a file name through JCL parameters instead of hard-coding it in the program.

**Example:** Save as `day25.py` and run it as `python day25.py --file accounts.csv` (use the `accounts.csv` from Day 14, or any small CSV you have).
```python
import argparse
import csv
import logging

logging.basicConfig(level=logging.INFO)

parser = argparse.ArgumentParser()
parser.add_argument("--file", required=True)
args = parser.parse_args()

logging.info("Reading %s", args.file)
with open(args.file) as f:
    rows = list(csv.DictReader(f))
logging.info("Read %d rows", len(rows))
for row in rows:
    print(row)
```
The filename `accounts.csv` here is the teaching filename from Day 14, used only as the example argument. `%s` in the logging message is a placeholder that logging fills in with the filename. `%d` is a placeholder for a whole number (the row count).

**Expected output:** (with the Day 14 file, which has 3 rows)
```
INFO:root:Reading accounts.csv
INFO:root:Read 3 rows
{'name': 'Asha', 'balance': '500'}
{'name': 'Ben', 'balance': '2500'}
{'name': 'Cara', 'balance': '800'}
```
The exact `INFO:root:` prefix is logging's default format. The row count and rows will match your own file if you use a different one.

**Exercise:**
1. Take your Day 14 program (load accounts from CSV, print low-balance accounts).
2. Add logging: `logging.basicConfig(level=logging.INFO)` at the top, and `logging.info(...)` calls when the program starts reading the file and when it has read the rows.
3. Add an `argparse` argument called `--file` (required), and use `args.file` as the filename instead of a hard-coded name.
4. Run it as `python day25.py --file accounts.csv` and check the log lines appear and the low-balance accounts print. Then run it without `--file` and check argparse prints its own usage error and stops — that is the expected behaviour, not a bug in your code.

**Check:** The program runs without error when you pass `--file` with a real filename. The log lines appear, and the low-balance accounts print. Running without `--file` gives argparse's usage error. You can explain what logging is for (compared with `print`), and how `args.file` gets its value.

### Day 26 — Project Day 1

**Goal:** By end of day, you can define your final project in writing, set up its files, and write its first working function.

**Syntax:** No new syntax today. You are using only what Days 1-25 taught: variables, functions, files, dictionaries, classes, and tests. If you need a reminder, re-read that day's Syntax section.

**Example:** This is a starting structure, not a finished project. Create a folder called `batch_log_analyzer` (or `account_csv_cleaner` if you picked the alternative) and inside it create these files:
```
batch_log_analyzer/
  README.md
  analyzer.py
  sample.log
```
Put this first function in `analyzer.py`:
```python
def parse_line(line):
    line = line.strip()
    if not line:
        return None
    parts = line.split()
    return {"job": parts[0], "status": parts[1]}
```
The sample log line here is illustrative: a line like `PAYROLL OK` splits into two parts, `PAYROLL` and `OK`. `parse_line` returns a dictionary `{"job": "PAYROLL", "status": "OK"}` for a normal line, and `None` for a blank line. `None` means "no result", and the rest of the program must check for it before using the dictionary.

**Expected output:** There is no program output today. The check is the files: the folder exists, `README.md` exists and says what the project does, `analyzer.py` exists with one function in it, and that function returns the right dictionary for a test line. Test it by hand in a terminal:
```python
>>> from analyzer import parse_line
>>> parse_line("PAYROLL OK")
{'job': 'PAYROLL', 'status': 'OK'}
>>> parse_line("")
None
```

**Exercise:**
1. Pick your final project. Recommended for Track A: Batch Log Analyzer — read synthetic batch/JCL logs, flag failures, summarise by job, output JSON + report. Alternative: Account CSV Cleaner — read messy CSV, clean strings, validate balances, write clean CSV + error report.
2. Write a README (one page, plain words): what the project does, what input it takes, what output it produces, and how to run it.
3. Create the file structure (folder, main Python file, sample input file).
4. Write exactly 1 function and test it by hand in the terminal, as in the Example above. Do not write the whole project today — 1 function is the goal.

**Check:** The folder, README, main file, and sample input file all exist. The README says what the project does and how to run it. Your 1 function returns the right result for a test input. You can explain, in your own words, what the finished project will do and what is still missing.

### Day 27 — Project Day 2

> **Adaptation note (added Dec 17, 2026, at Charan's approval):** Charan's actual project path differs from the plan below, and the adapted version is what gets checked. Day 26 closed in `pybasics/batch_log_analyzer/` (analyzer.py with `parse_line`, sample.log with PAYROLL-style lines). Day 27 was built instead as `day27.py` in a separate folder, `pybasics/batch_log_analyzer_day2/`, reading `sample2.log` with JOB-ID lines and lowercase statuses (`JOB-123 ok`, `JOB-123 failed`, plus no-status `JOB-998` lines and a blank line). It uses split lines, not regex — regex is not required when each line is exactly "job status". Buckets are ok / failed / na, with blank lines skipped and counted separately, and a missing input file handled with a friendly message. Day 27 closed Dec 16, 2026 after fixing a duplicated-`elif` bug that counted no-status lines as ok. Day 28 therefore stays in `batch_log_analyzer_day2/`: add `report.json` output of the per-job summary (blank count printed separately, not in the JSON) and 3 pytest tests locking in the Day 27 bugs (no-status counts as na, blank line skipped, write_report round-trip). Reuniting the two project folders is deferred to Day 29 polish/README, so each day changes one thing at a time.

**Goal:** By end of day, you can build the core of your project: read the input file, process it with functions or classes, and handle errors without crashing.

**Syntax:** No new syntax today. You are combining file reading (Day 11/12), functions (Day 8), dictionaries (Day 4), classes (Day 19/20), regex (Day 24), and `try` / `except` (Day 13). If you need a reminder, re-read that day's Syntax section.

**Example:** This is a core function for the Batch Log Analyzer, built on the Day 26 `parse_line` idea. Add it to `analyzer.py`:
```python
import re

def summarize(log_lines):
    summary = {}
    for line in log_lines:
        match = re.search(r"JOB-\d+", line)
        job = match.group(0) if match else "UNKNOWN"
        status = "FAILED" if "FAILED" in line else "OK"
        if job not in summary:
            summary[job] = {"ok": 0, "failed": 0}
        if status == "FAILED":
            summary[job]["failed"] += 1
        else:
            summary[job]["ok"] += 1
    return summary
```
The log lines here are illustrative. `re.search` finds the first match in a line (unlike `findall`, which finds all of them). `match.group(0)` is the matched text itself, for example `JOB-123`. The summary is a dictionary of dictionaries: each job maps to a count of OK lines and FAILED lines.

**Expected output:** There is no fixed program output today — the check is the function. Test it by hand in a terminal with illustrative lines:
```python
>>> summarize(["JOB-123 OK", "JOB-123 FAILED", "JOB-456 OK"])
{'JOB-123': {'ok': 1, 'failed': 1}, 'JOB-456': {'ok': 1, 'failed': 0}}
```
JOB-123 appears twice (once OK, once FAILED), so its counts are ok 1, failed 1. JOB-456 appears once (OK), so its counts are ok 1, failed 0.

**Exercise:**
1. Write the core of your project. For the Batch Log Analyzer: read the log file, extract the job ID from each line (use the Day 24 regex), decide if the line is a failure, and count OK and FAILED lines per job.
2. Use functions or a class — do not put everything in one long block of top-level code.
3. Handle errors: a missing input file must print a friendly message (Day 13), and a line with no job ID must not crash the program (count it as UNKNOWN, or skip it — pick one and write it in the README).
4. Run the core on your sample input file and check the counts by hand: count the OK and FAILED lines for one job yourself and compare.

**Check:** The program runs without error on your sample input. The counts for at least one job match a count you did by hand. A missing file gives a friendly message, not a crash. A line with no job ID does not crash. You can explain, in your own words, what the core does step by step.

### Day 28 — Project Day 3

**Goal:** By end of day, you can add output (a file, JSON, or a report) to your project, and write 3 tests that pass.

**Syntax:** No new syntax today. You are combining JSON output (Day 18), file writing (Day 12), and pytest (Day 21). If you need a reminder, re-read that day's Syntax section.

**Example:** This is an output function for the Batch Log Analyzer. Add it to `analyzer.py`:
```python
import json

def write_report(summary, filename):
    with open(filename, "w") as f:
        json.dump(summary, f, indent=2)
```
`json.dump` with `indent=2` writes the summary dictionary as readable JSON (Day 18). The filename here is illustrative — call it `report.json` in your test. After writing, open `report.json` in VS Code and check it matches the summary your core produced.

**Expected output:** There is no printed output today — the check is the file and the tests. Test the output function by hand:
```python
>>> write_report({'JOB-123': {'ok': 1, 'failed': 1}}, "report.json")
```
Then `report.json` should contain:
```json
{
  "JOB-123": {
    "ok": 1,
    "failed": 1
  }
}
```
And `pytest` should report `3 passed` for the 3 tests you write in the Exercise.

**Exercise:**
1. Add output to your project: for the Batch Log Analyzer, write the summary to a JSON file (and, if you like, a short text report too). For the Account CSV Cleaner, write the clean CSV and an error report.
2. Write 3 pytest tests for your project (for example: one test for the parsing function, one for the counting function, and one for the output function). Put them in a test file, for example `test_analyzer.py`.
3. Run `pytest`. If a test fails, read the failure message, fix the code or the test, and run `pytest` again until the summary says `3 passed`.
4. Open the output file in VS Code and check it matches what your core produced — the numbers in the file must be the same as the numbers your program counted.

**Check:** `pytest` reports `3 passed` and no failures. The output file exists and its numbers match the counts your program produced. You can explain what each of the 3 tests checks and why.

### Day 29 — Project Day 4

**Goal:** By end of day, you can clean up your project, write a README that tells someone else how to run it, and commit + push it to GitHub from your personal laptop only.

**Syntax:** No new syntax today. Today is polish, not new learning. Use only what Days 1-28 taught.

**Example:** Your README should have these four parts, in plain words. This is a template — fill it in with your project's real details:
```
# Batch Log Analyzer

What it does: reads batch log lines, counts OK and FAILED lines per job, writes a JSON report.

How to run it:
  python analyzer.py --file sample.log

Sample input (sample.log):
  JOB-123 OK
  JOB-123 FAILED
  JOB-456 OK

Sample output (report.json):
  {"JOB-123": {"ok": 1, "failed": 1}, "JOB-456": {"ok": 1, "failed": 0}}
```
The sample input and output here are illustrative, from the Day 27 teaching values. Your README must use your project's real sample input and real output — do not copy these numbers unless they are actually yours.

**Expected output:** There is no program output today. The check is the finished project: clean code, a README with how to run it, sample input, sample output, and tests that pass. Then the GitHub step below.

**Exercise:**
1. Clean your code: remove any test prints, unused variables, and commented-out code. Make sure every function has a clear name and every variable name says what it holds.
2. Finish the README: what the project does, how to run it (the exact command), sample input, and sample output. A stranger should be able to run it from the README alone.
3. Run `pytest` one last time and check it still says `3 passed` (or more, if you wrote more tests).
4. Commit + push to GitHub from your personal laptop only — never from the work laptop. The repo is `shop99-charan/mftoai`, folder `mftoai/pybasics/` (or a project folder inside it). Check on github.com that the files are there after the push.

**Check:** The code is clean, the README lets a stranger run the project, `pytest` passes, and the files are visible on GitHub after the push from your personal laptop. You can explain, in your own words, what each file in the project does.

### Day 30 — Final gate

**Goal:** By end of day, you can prove the foundation without help: write a program from scratch, closed-book, with no Copilot, that reads a CSV, groups by key, computes a mean, and writes JSON — and explain your final project out loud in 5 minutes. Personal laptop only. Pass both parts = Week 5 starts. If not, repeat Days 15-21 first.

**Syntax:** No new syntax today. This is a gate, not a lesson. You may use only what Days 1-29 taught. Closed-book means: no looking at this plan, no looking at your old code, no Copilot, no asking Muse. You may use Python's own error messages and the terminal.

**Example:** There is no example program today — that would defeat the gate. The task is described in the Exercise below. The only example is the shape of the input and output, so you know what "done" looks like.

Sample input CSV (illustrative — your gate file will be different, but in this shape):
```
dept,salary
Mainframe,80000
Mainframe,90000
Payments,70000
```
Sample output JSON (from the illustrative input above: Mainframe mean is (80000 + 90000) / 2 = 85000; Payments mean is 70000 / 1 = 70000):
```json
{
  "Mainframe": 85000.0,
  "Payments": 70000.0
}
```

**Expected output:** Your program's output JSON must match the mean for each group in your gate file, calculated by hand. The numbers above are for the illustrative sample only — your gate file's numbers will be different, and your output must match those numbers, not these.

**Exercise:**
1. Part 1 — on your personal laptop, closed-book, no Copilot: write a program that (a) reads a CSV file with at least two columns (a group key and a number), (b) groups the rows by the key, (c) computes the mean (average) of the numbers in each group, and (d) writes the result to a JSON file in the form `{"GroupName": mean, ...}`.
2. Check Part 1 by hand: pick one group, add its numbers yourself, divide by how many there are, and compare with the JSON. If they do not match, find the error and fix it — still closed-book.
3. Part 2 — explain your final project out loud in 5 minutes, without notes: what it does, what input it takes, what output it produces, how the code is organised (which functions/classes do what), and one thing that was hard and how you fixed it. Record it or do it with someone listening, so you cannot skip it.
4. If you pass both parts, Week 5 (FastAPI/Docker) starts. If you do not pass both, repeat Days 15-21 first — do not move on and hope it clicks later.

**Check:** Part 1 runs without error, the JSON file exists, and every group's mean matches a hand calculation. Part 2 is a full 5-minute explanation that covers what the project does, its input and output, its structure, and one hard problem you fixed. Both parts must pass — one without the other is not a pass.

---

## Final Project (Days 26-30) — pick one
**Recommended for Track A:** Batch Log Analyzer — read synthetic batch/JCL logs, flag failures, summarise by job, output JSON + report. Uses files, dicts, classes, regex, logging, tests.
**Alternative:** Account CSV Cleaner — read messy CSV, clean strings, validate balances, write clean CSV + error report.

## What this unlocks next
- **Weeks 5-8:** FastAPI + Docker + Project 1 (batch log parser as an API). You will already know functions, files, JSON, classes, tests.
- **Weeks 9-12:** LLM APIs + RAG + COBOL Business Rules Extractor prototype. You will already know APIs, JSON, evals mindset.
- **After Day 90:** Modernization case study, cloud cert (only if target postings require it), bridge interviews.

## Daily routine (30-60 min)
1. 10 min: read/revise yesterday's code.
2. 25-40 min: today's topic + exercise — type every line yourself.
3. 5-10 min: write 2 lines in a log: what worked, what confused you. Bring confusion here, do not skip it.
Miss a day? Do not do two days in one sitting. Do the next day, keep moving.
