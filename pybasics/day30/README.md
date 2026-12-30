# Day 30 - Department Salary Summary

This project reads department and salary records from `sample.csv`.
Data in `sample.csv` is as below
dept,salary
Mainframe,80000
Mainframe,90000
Payments,70000

`day30.py` calculates the mean salary for each department. It totals salaries and counts records for each department, then divides the total by the count.

Example summary:

```json
{
  "Mainframe": 85000.0,
  "Payments": 70000.0
}
```

The output contains only the department and its mean salary.