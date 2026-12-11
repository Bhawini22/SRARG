import csv
import os

# Read student data
with open("data/students.csv", "r") as file:
    reader = csv.DictReader(file)
    students = list(reader)

print("STUDENT RESULT ANALYSIS SYSTEM")
print("--------------------------------")

for student in students:
    print("Name:", student["student_name"])
    print("Roll Number:", student["roll_number"])

    subjects = ["English", "Mathematics", "Science",
                "Social_Studies", "Computer"]

    total = sum(int(student[sub]) for sub in subjects)
    percentage = total / 5

    print("Total Marks:", total)
    print("Percentage:", percentage, "%")

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"

    print("Grade:", grade)
    print("--------------------------------")