# day15.py — transcribed from Charan's work-laptop photos, Dec 10, 2026
# His own code, not new code. Copy to mftoai/pybasics/ on the PC laptop and push from there only.
# Note: closing bracket on line 2 and the exact dash count on the separator line
# were at the photo edge; transcribed as read, verified to run here.
### SET
job_codes = ["JOB1", "JOB2", "JOB1", "JOB3", "JOB2", "JOB1", "JOB8", "JOB88", "JOB77", "JOB66"]
print("List          :", job_codes, "count:", len(job_codes))
job_codes.append("JOB99")
print("New List      :", job_codes, "count:", len(job_codes))
job_codes.remove("JOB99")
print("New List1     :", job_codes, "count:", len(job_codes))
unique = set(job_codes)
job_codes_list_set = list(set(job_codes))
job_codes_list = list(job_codes)
print("Set           :", unique, "count:", len(unique))
print("Back to list  :", sorted(unique))
print("job_codes_list:", job_codes_list_set, "count:", len(job_codes_list_set))
print("job_codes     :", job_codes_list, "count:", len(job_codes_list))
##
#Learning:
#A Set removed duplicates but it did not sort the items in the list
#So, 'sorted' had to be added to sort the items inside the 'set'
#A Set, you cannot get the value of an item by its position, while it
#be done in List
print('------------------------------------------------------------')
#### Additional learning
print("job_codes in while loop")
i = 0
while i < len(job_codes):
    print(f"job_codes[{i}]:", job_codes[i])
    i=i+1
####
i = 0
while i < len(job_codes_list):
    print(f"job_codes_list[{i}]:", job_codes_list[i])
    i=i+1
####
# This one failed as unique stores a 'set'
# i = 0
# while i < len(unique):
#     print(f"unique[{i}]:", unique[i])
#     i=i+1
#####
### TUPLE
job_dept = ("HR", "IT", "HR", "Finance", "IT", "HR")
print("Ordered-group - job_dept:", job_dept, "count:", len(job_dept))
## append and remove does not work on an Ordered-group "()"
# job_dept.append("Admin")
# job_dept.remove("Admin")
unique_dept = set(job_dept)
print("unique_dept  :", unique_dept, "count:", len(unique_dept))
print("unique_dept_s:", sorted(unique_dept))
job_dept_list = list(job_dept)
print("job_dept_list:", job_dept_list, "count:", len(job_dept_list))
print("job_dept in while loop")
i = 0
while i < len(job_dept):
    print(f"job_dept[{i}]:", job_dept[i])
    i=i+1
