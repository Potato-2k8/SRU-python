marks = [67, 69, 49, 34]
bonus = list(map(lambda x: x + 5, marks))
passed = list ( filter(lambda x : x >= 50, bonus))

print("Marks aftre bonus", bonus)
print("Students scoring atlest 50 : ", passed)