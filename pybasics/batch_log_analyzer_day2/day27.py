import json
import logging

logging.basicConfig(level=logging.INFO)
logging.info("started")

row_count = 0
row_blank = 0
file_name = "sample2.log"
logging.info("Reading %s", file_name)
rows = []
summary = {}
try:
    with open(file_name) as f:
        for row in f:
            parts = row.split()
            if not parts:
                row_blank = row_blank + 1
            else:
                row_count = row_count + 1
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
                elif status == "na":
                    summary[job]["na"] +=1
                else:
                    summary[job]["ok"] +=1    
    print(json.dumps(rows))
    print(summary)
    logging.info("Read %d row(s); blank %d row(s)", row_count, row_blank)
    logging.info("finished")
except FileNotFoundError:
    print("File not found: ", file_name)
    print(f"File {file_name} not found: ")
#>>> summarize(["JOB-123 OK", "JOB-123 FAILED", "JOB-456 OK"])
#{'JOB-123': {'ok': 1, 'failed': 1}, 'JOB-456': {'ok': 1, 'failed': 0}}
