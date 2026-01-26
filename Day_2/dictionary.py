# dict1 = {"key1": [1, 2, 3, 4, 5], "key2": "value2"}

# [("key1", [1,2,3,4,5]), ("key2", "value2")]
# # print(dict1)
# # print(dict1.keys())
# # print(dict1.values())
# print(dict1.items())
# i = 0
# for key, value in dict1.items():
#     print(key)
#     print(value)
#     print(i)
#     i += 1


# # list_1 = [(1, 2), (3, 4), (5, 6), (7, 8)]

# # for key, value in list_1:
# #     print(f"key is {key}")
# #     print(f"value is {value}")

a = "A"
c = "C"
e = "E"


dict2 = {"a": "A", "b": "B", "c": "C"}
print(a)

# print(dict2["a"])
# print(dict2["b"])
# print(dict2["d"])
print(dict2.get("a", "bhetena"))
print(dict2)

dict2.update({"d": "D"})

print(dict2)

# dict1 = {"key1": "value1", "key2": "value2"}

# dict1["key1"]
# print(dict1.get("key3", "default"))

# dict1.update({"key3": "value3"})

# print(dict1)
