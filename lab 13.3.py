stack = []

stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)

print(stack)

while len(stack) > 0:
    removed = int(input("What do you want to remove: "))

    if removed in stack:
        stack.remove(removed)
        print("Removed : ", removed)
        print(stack)
    else:
        print("Item not found!")

print("Stack is empty")