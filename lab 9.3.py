def sum_marks (marks, n):
    if n ==0:
        return 0
    return marks[n-1] + sum_marks(marks, n-1)
marks = [67, 69, 42, 49, 21]
total = sum_marks(marks, len(marks))
print("total marks", total)