stack = []

stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)

print(stack)

while len(stack) > 0:
    removed = input("What do you want to remove (or Done?): ")

    if removed == "Done":
        break

    removed = int(removed)

    if removed in stack:
        stack.remove(removed)
        print("Removed:", removed)
        print(stack)
    else:
        print("Item not found")

print("Stack : ",stack)
