Batch Log Analyzer

This project reads batch log lines, groups them by job name, counts their statuses, and writes the summary to `report.json`.

Contains the main analyzer functions:

- `parse_line(line)` splits a log line into a job name and status. Lines without a status receive `"na"`; blank lines return `None`.
- `count_statuses(lines)` counts `ok`, `failed`, and `na` results for each job.
- `write_report(summary, filename)` writes the summary dictionary to a JSON file.

Running `python analyze` reads `sample.log`, creates `report.json`, and prints the summary.

## sample.log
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