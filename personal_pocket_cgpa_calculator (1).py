# COS202 Assignment
# Personal Pocket CGPA Calculator (PPC)

print("PERSONAL POCKET CGPA CALCULATOR")

n = int(input("How many courses: "))

total_points = 0
total_units = 0

for i in range(n):
    print("\nCourse", i + 1)
    unit = int(input("Credit unit: "))
    score = float(input("Score (0-100): "))

    if score >= 70:
        grade = "A"
        gp = 5
    elif score >= 60:
        grade = "B"
        gp = 4
    elif score >= 50:
        grade = "C"
        gp = 3
    elif score >= 45:
        grade = "D"
        gp = 2
    else:
        grade = "F"
        gp = 0

    print("Grade:", grade)

    total_points = total_points + (gp * unit)
    total_units = total_units + unit

gpa = total_points / total_units

print("\nTotal Units:", total_units)
print("Total Points:", total_points)
print("GPA =", round(gpa, 2))

if gpa >= 4.50:
    print("Class: First Class")
elif gpa >= 3.50:
    print("Class: Second Class Upper")
elif gpa >= 2.40:
    print("Class: Second Class Lower")
elif gpa >= 1.50:
    print("Class: Third Class")
elif gpa >= 1.00:
    print("Class: Pass")
else:
    print("Class: Fail")
