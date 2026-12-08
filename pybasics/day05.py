score = int(input("Enter Score:"))
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "Fail"
print(f"Score: {score}, Grade: {grade}")