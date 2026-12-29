def calculate_result(marks):
    total = sum(marks)
    average = total / len(marks)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    elif average >= 35:
        grade = "E"
    else:
        grade = "F"

    result = "PASS" if all(mark >= 35 for mark in marks) else "FAIL"

    return total, average, grade, result