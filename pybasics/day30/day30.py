import csv
import json

def mean_salary(records):
    total_sal = {}
    count = {}

    for row in records:
        strDept = row["dept"]
        fSal = float(row["salary"])

        if strDept not in total_sal:
            total_sal[strDept] = 0
            count[strDept] = 0

        total_sal[strDept] += fSal
        count[strDept] += 1

        summary = {}

        for strDept in total_sal:
            summary[strDept] = total_sal[strDept] / count[strDept]

    return summary

def write_json(reportname, data):
    with open(reportname, "w") as f:
        json.dump(data, f, indent=2)

with open("sample.csv") as f:
    reader = csv.DictReader(f)
    rows = [row for row in reader]

final_summary = mean_salary(rows)
print(final_summary)
write_json("report.json", final_summary)