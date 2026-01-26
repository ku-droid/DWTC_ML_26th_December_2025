from collections import namedtuple
# (x = 1, y = 2)
Point = namedtuple("Point", ["x", "y"])

p = Point(10, 20)


print(p.x)
print(p.y)

# items = [1, 2, 3, 4, 5, 6, 7]

# list_a = [item for item in items if item % 2 == 0]

# print(list_a)



# dict_1 = {'a': 1, "b": 2}

# dict_2 = {key: value for key,value in dict_1.items() if key == 'a'}

# print(dict_2)