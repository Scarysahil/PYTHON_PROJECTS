def student_grade(name, score):
    if score >= 80:
        return name + " has Grade A"
    elif score >= 70:
        return name + " has Grade B"
    elif score >= 60:
        return name + " has Grade C"
    elif score >= 50:
        return name + " has Grade D"
    else:
        return name + " has Grade Failed"


name = input("Enter the student's name: ")
score = int(input("Enter the student's score: "))
result = student_grade(name, score)
print(result)