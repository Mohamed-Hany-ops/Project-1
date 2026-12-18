name = input("Enter student name: ")

math = float(input("Math grade: "))
english = float(input("English grade: "))
computer = float(input("Computer grade: "))

average = (math + english + computer) / 3

if average >= 85:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 65:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("Student:", name)
print("Average:", round(average, 2))
print("Grade:", grade)
print("Status:", "Passed" if average >= 50 else "Failed")
