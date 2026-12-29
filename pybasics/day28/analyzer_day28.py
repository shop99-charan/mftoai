import json

def parse_line(line):
    parts = line.split()
    if not parts:
        return None
    if len(parts) < 2:
        return parts[0], "na"
    print("Parsing line:", parts[0], parts[1])
    return parts[0], parts[1]

def count_statuses(lines):
    summary = {}
    for line in lines:
        parsed = parse_line(line)
        if parsed is None:
            continue
        job, status = parsed
        if job not in summary:
            summary[job] = {"ok": 0, "failed": 0, "na": 0}
        if status == "failed":
            summary[job]["failed"] += 1
        elif status == "na":
            summary[job]["na"] += 1
        else:
            summary[job]["ok"] += 1
    return summary

def write_report(summary, filename):
    with open(filename, "w") as f:
        json.dump(summary, f, indent=2)

if __name__ == "__main__":
    file_name = "sample2.log"
    try:
        with open(file_name) as f:
            summary = count_statuses(f)
    except FileNotFoundError:
        print(f"File {file_name} not found")
    else:
        write_report(summary, "report.json")
        print("Wrote report.json")
        print(summary)
