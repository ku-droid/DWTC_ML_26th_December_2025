from functools import reduce


def square(x):
    return x ** 2


square = lambda x: x ** 2

def get_age(person):
    return person['age']

people = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 25},
    {'name': 'Charlie', 'age': 35}
]

people.sort(key=get_age)


people.sort(key=lambda p: p['age'])








check = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check(7))  # Odd




# map reduce filter
def double(x):
    return x * 2

numbers = [1, 2, 3, 4]
result = list(map(double, numbers))


def is_even(x):
    return x % 2 == 0

numbers = [1, 2, 3, 4, 5]
evens = list(filter(is_even, numbers))

result = list(map(lambda x: x * 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))


numbers = [1, 2, 3, 4]

total = 0
for n in numbers:
    total += n



from functools import reduce

numbers = [1, 2, 3, 4]
total = reduce(lambda a, b: a + b, numbers)

print(total)  # 10


numbers = [10, 45, 2, 99, 34]

max_value = reduce(lambda a, b: a if a > b else b, numbers)
print(max_value)  # 99

# Use reduce() only when it makes intent clearer than a loop.
