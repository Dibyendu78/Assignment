# Q1: Student Grade Calculator (User Input)

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

students = {}

n = int(input("Enter number of students: "))

for _ in range(n):
    name = input("Enter student name: ")
    marks = float(input(f"Enter marks for {name}: "))
    students[name] = marks

print("\n--- Student Grade Report ---")
for name, marks in students.items():
    print(f"{name}: {marks} → Grade: {get_grade(marks)}")
