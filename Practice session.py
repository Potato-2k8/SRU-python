marks = [52, 25, 36, 54, 94]

def calculate_avg(marks):
    average = sum(marks) / len(marks)
    return average

def find_grade(average):
    if average <= 100 and average >= 90:
        return "A"
    elif average < 90 and average >= 80:
        return "B"
    elif average < 80 and average >= 70:
        return "C"
    elif average < 70 and average >= 55:
        return "D"
    elif average < 55 and average >= 40:
        return "E"
    elif average < 40 and average >= 0:
        return "F"
    else:
        return "Invalid Marks"

def result(avg, grade):
    if avg >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("Average marks:", avg)
    print("Grade:", grade)
    print("Result:", result)


average = calculate_avg(marks)
grade = find_grade(average)
result(average, grade)
