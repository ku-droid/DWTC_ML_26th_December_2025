from functools import reduce

numbers = [1, 2, 2, 3, 4, 5, 6, 7]


def square(n):
    return n**2

print(list(map(lambda x: x**2, numbers)))

print(list(filter(lambda x: x % 2 == 0, numbers)))

print(reduce(lambda x, y: x * y, numbers))

print(list(map(square, numbers)))
