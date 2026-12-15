
print("====================================")
print("     STUDENT GRADE & GWA CALCULATOR")
print("====================================")

name = input("Enter Student Name: ")

num_subjects = int(input("Enter Number of Subjects: "))

total = 0

for i in range(num_subjects):
    print("\nSubject", i + 1)

    subject = input("Enter Subject Name: ")
    grade = float(input("Enter Grade: "))

    total += grade

gwa = total / num_subjects

print("\n====================================")
print("          STUDENT GRADE REPORT")
print("====================================")

print("Student Name:", name)
print("Number of Subjects:", num_subjects)
print("General Weighted Average:", round(gwa, 2))

if gwa <= 1.75:
    print("Remarks: Excellent")
elif gwa <= 2.50:
    print("Remarks: Good")
elif gwa <= 3.00:
    print("Remarks: Passed")
else:
    print("Remarks: Failed")

print("====================================")
print("       Thank you for using!")
print("====================================")
