# a = [1, 2, 3, 4, 5]
b = ["a", "b", "c", "d", "e", "f"]

# c = list(zip(b, a))

# dict_c = dict(c)

# print(c)
# print(dict_c)


for a, b in enumerate(b, start=1):
    print(a, b)
