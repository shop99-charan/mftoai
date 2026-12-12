import re

lines = [
    "2026-12-07 JOB-123 started",
    "2026-12-07 JOB-4567 failed",
    "2026-12-07 JOB-01 01 in-progress",
    "No job here",
    "2026-12-07 JOB-89 finished",
]
for line in lines:
    found = re.findall(r"JOB-\d+", line)
    print(line, "->", found)
print("----------------------------------------")
for line in lines:
    found = re.findall(r"JOB-\d", line)
    if(found==[]):
        print(line, "-> [none]")
    else:
        print(line, "->", found)
print("----------------------------------------")
for line in lines:
    print("Line length:", len(line))
print("List length:", len(lines))
