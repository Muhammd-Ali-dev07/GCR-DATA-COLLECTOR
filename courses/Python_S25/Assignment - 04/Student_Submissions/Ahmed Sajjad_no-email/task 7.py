import os
os.system("cls")


def grader(marks):
    if marks>100:
        return "Invalid marks! Cannot be more than 100"
    if marks < 0:
        return "Invalid marks! Cannot be negative"
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "B+"
    if marks >= 70:
        return "C+"
    if marks >= 60:
        return "D"
    if marks <= 60:
        return "F"

print("GRADE CALCULATOR")
while True:
    student_marks = int(input("Enter marks (0-100) or 'quit' to exit: "))
    
    if student_marks == "quit":
        print("Goodbye!")
        break
    grade = grader(student_marks)
    print(f"Grade: {grade}")
    print(f"Marks entered: {student_marks}")











































# grade=grader(marks)
# print("your grade is:",grade)