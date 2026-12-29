# Day 29 - Batch Log Analyzer

This project reads batch log lines, groups them by job name, counts their statuses, and writes the summary to `report.json`.

## analyzer_day29.py

Contains the main analyzer functions:

- `parse_line(line)` splits a log line into a job name and status. Lines without a status receive `"na"`; blank lines return `None`.
- `count_statuses(lines)` counts `ok`, `failed`, and `na` results for each job.
- `write_report(summary, filename)` writes the summary dictionary to a JSON file.

Running `python analyzer_day29.py` reads `sample2.log`, creates `report.json`, and prints the summary.

## sample2.log
JOB-123 ok
JOB-998
JOB-4567 ok
JOB-123 failed

JOB-998

## report.json
{
  "JOB-123": {
    "ok": 1,
    "failed": 1,
    "na": 0
  },
  "JOB-998": {
    "ok": 0,
    "failed": 0,
    "na": 2
  },
  "JOB-4567": {
    "ok": 1,
    "failed": 0,
    "na": 0
  }
}

## test_analyzer_day29.py

Contains pytest tests for the three analyzer functions:

- Tests that `parse_line()` handles normal, failed, missing-status, and blank lines.
- Tests that `count_statuses()` creates the correct job-by-status summary.
- Tests that `write_report()` creates valid JSON containing the expected summary.

Run the tests - test_analyzer_day29.py from day29 folder:

```powershell
python -m pytest -v
```

Note:
This day29 folder is the final version; batch_log_analyzer/ and batch_log_analyzer_day2/ are earlier drafts