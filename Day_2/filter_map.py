a = [1, 2, 3, 4, 5, 6, 7, 8]

def check_even(x):
    return x % 2 == 0

b = list(filter(lambda x: x % 2 == 0, a))
b = list(filter(check_even, a))

print(b)


a = [1, 2, 3, 4, 5]

b = list(map(lambda x: x * 2, a))
print(b)


def double(x):
    return x * 2

a = [1, 2, 3, 4, 5]

b = list(map(double, a))
print(b)