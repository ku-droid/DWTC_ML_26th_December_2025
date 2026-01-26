sum = 3


def add(a, b):
    global sum
    sum = a + b
    # return sum


added_value = add(1, 2)
print(added_value)
print(sum)
