def get_letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

# Input
student_name = input("Enter the student name: ")
grade1 = float(input("Enter a grade: "))
grade2 = float(input("Enter a grade: "))
grade3 = float(input("Enter a grade: "))
grade4 = float(input("Enter a grade: "))
grade5 = float(input("Enter a grade: "))

# average calc
grades = [grade1, grade2, grade3, grade4, grade5]
average = sum(grades) / 5

# results
print("Student Name:", student_name)
print("Average:", average)
print("Letter Grade:", get_letter_grade(average))
input("press enter to exit")