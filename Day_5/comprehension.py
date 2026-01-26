# # # a = [1, 2, 3, 4, 5]
# # # a = "abcde"
# # # "a" * 2

# # # b = [x.upper() for x in a if x in "aeiou"]

# # # print(b)
# # # b = []
# # # for items in a:
# # #     if items % 2 != 0:
# # #         b.append(items)

# # # print(b)
# # # a = [0, 1, 2]
# # # b = [0, 1, 2]


# # # c = [[i * j for j in a] for i in b]

# # # [[0, 0, 0], [0, 1, 2], [0, 2, 4]]

# # # print(c)


# # #  {key_expression: value_expression for item in iterable}

# # x = 2
# # x * 2

# # dictionary_1 = {"name": "ram", "number": 8989898}
# # new = {key1: value1 for key1, value1 in dictionary_1.items() if key1 == "name"}

# # print(new)

# # # unique identifier

# # list_name = ["ram", "shyam", "hari"]

# # final_dictionary = {v: k for k, v in dictionary_1.items()}

# # print(final_dictionary)

# # list_1 = (1, 2, 3, 4, 5)
# # list_2 = ("a", "b", "c", "d")

# # print(list(zip(list_1, list_2)))
# nested_list = [[1, 2, 3, 4], [5, 6, 7, 8, 9]]

# # [1,2,3,4,5,6,7,8]

# b = []

# for sublist in nested_list:
#     for item in sublist:
#         b.append(item)


# flat = [items for sublist in nested_list for items in sublist]

# print(flat)
# matrix = [[1, 2, 3], [1, 2, 3]]

# print(matrix)

# transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]

# print(transposed)
a = {1, 2, 3, 3}
a = set(a)

b = {items + 1 for items in a}
print(b)
