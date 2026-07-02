def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 45:
        return "D"
    else:
        return "F"


# Taking marks for 5 students
for i in range(5):
    marks = int(input(f"Enter marks of Student {i+1}: "))
    grade = get_grade(marks)
    print(f"Student {i+1} Grade: {grade}")