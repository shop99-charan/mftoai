import datetime

jobs = [
    {"name": "REPORTS", "date": "2026-12-05"},
    {"name": "PAYROLL", "date": "2026-12-01"},
    {"name": "BACKUP", "date": "2026-12-10"},
    {"name": "ADMIN", "date": "2026-12-08"},
    {"name": "DBA", "date": "2026-12-02"},
]
ordered = sorted(jobs, key=lambda j: j["date"])
for job in ordered:
    print(f"{job['date']}: {job['name']}")

start = datetime.date.fromisoformat("2026-12-01")
end = datetime.date.fromisoformat("2026-12-10")
print("Days between:", (end - start).days)
