def parse_line(line):
    line = line.strip()
    if not line:
        return None
    parts = line.split()
    if len(parts) < 2:
        return {"job": parts[0], "status": "No status available"}
    else:
        return {"job": parts[0], "status": parts[1]}

row = parse_line("PAYROLL OK")
print(row)