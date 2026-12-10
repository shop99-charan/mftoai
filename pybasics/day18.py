import json

with open("employees.json") as f:
    employees = json.load(f)

n=0
for emp in employees:
    print(f"{emp['name']} — {emp['dept']}")
    n=n+1
print(f"There were {n} employee details in the file")

new_emp = {"name": "Dan", "dept": "Support"}
with open("one_employee.json", "w") as f:
    json.dump(new_emp, f, indent=2)
print("Wrote one_employee.json")