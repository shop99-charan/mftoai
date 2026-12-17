import json
import logging

logging.basicConfig(level=logging.INFO)
logging.info("started")

row_count = 0
file_name = "sample2.log"
logging.info("Reading %s", file_name)
rows = []
summary = {}
with open(file_name) as f:
    for row in f:
        row_count = row_count + 1
        parts = row.split()
        if len(parts) < 2:
            job = parts[0]
            status = "na"
        else:
            job = parts[0]
            status = parts[1]
        details = [job,status]
        rows.append(details)
        if job not in summary:
            summary[job] = {"ok": 0, "failed": 0, "na": 0}
        if status == "failed":
            summary[job]["failed"] +=1
        elif status == "failed":
            summary[job]["na"] +=1
        else:
            summary[job]["ok"] +=1    
print(json.dumps(rows))
print(summary)
logging.info("Read %d row(s)", row_count)
logging.info("finished")
#>>> summarize(["JOB-123 OK", "JOB-123 FAILED", "JOB-456 OK"])
#{'JOB-123': {'ok': 1, 'failed': 1}, 'JOB-456': {'ok': 1, 'failed': 0}}
