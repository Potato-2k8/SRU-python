def factt(items):
    if items == 1:
        return 1
    return items* factt(items-1)
print(factt(5))
