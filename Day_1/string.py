# # # # string1 = "Hahe"
# # # # string2 = "is"

# # # # print(string1 + string2)

# # # # print(string1[-1])

# # # # # string slice

# # # # string3 = "python"


# # # # print(string3.upper())
# # # # print(string3.lower())


# # # # print(string3.strip())


# # # # print(string3.replace())


# # # # print(string3.split())


# # # # print(string3.join())


# # # # print(string3.find())


# # # # print(string3.count())


# # # string1 = "    Hello"
# # # string2 = " "
# # # string3 = "World.   "

# # # string4 = string1 + string2 + string3
# # # string5 = "HeHeH"
# # # print(string5)
# # # print(string5.strip("H"))


# # # print(string5.join(['a', 'b', 'c']))

# # # print(string3.find('W'))


# # a = """
# # you are a helpful assistant which replies to the users question below
# # {}

# # {}

# # """.format("How are you?", "I am fine")

# # print(a)

# # # # name = "Bot"
# # # # first_format = "Hello %c"%'a'

# # # # print(first_format)
# # # num1 = 1
# # # name = "BOT"
# # # a = f"{name} {num1}is your name"
# # # print(a)


# # first_string = "hello"
# # second_string = "Ram"

# # print(
# #     f"The output of the first string is: {first_string} \n The output of the second string is  {second_string}"
# # )


# # word = "   Python.   "
# # word2 = "PythonP"
# # print(word.strip())
# # print(word2.strip('P'))
# # print(word)

# # word3 = word2.replace("P", "M")

# # print(word3)

# # word4 ="Hello my name is Bot"
# # print(word4.split())

# # print("-".join(word4.split()))


# a = "      Python.       "
# b = "-------Python.-----"

# c = b.strip("-")
# print(b)
# print(a)
# print(c)


# b = a.replace("P", "H")
# print(b)
# print(a)

# print(a.strip().find("P"))


# e = "this is box"
# name = "kushal bogati"

# print(e.title())
# print(name.title())

# print(e.lower().count("p"))

# print("hello %s" % name)

# a = """
# hello there
# my name is kushal
# {}
# {}
# """.format(
#     "bogati", "hello"
# )

# print(a)

# print(f"{name}")

# string1 = "abcd"
# for items in string1:
#     print(items)


# # HANDS-ON LAB EXERCISES - DAY 1
# # Exercise 1: Temperature Converter
# # python
# # # Create a program that converts between Celsius, Fahrenheit, and Kelvin
# # # Formulas:
# # # F = C * 9/5 + 32
# # # K = C + 273.15
# # # C = (F - 32) * 5/9
# # # Your code here
# # Exercise 2: String Analyzer
# # python
# # # Create a program that:
# # # 1. Takes a sentence as input
# # # 2. Counts vowels and consonants
# # # 3. Finds the longest word
# # # 4. Reverses each word
# # sentence = "Python programming is fun and powerful"


# a = "He is Ram"
# b = a.split()

# print(type(a))
# print(type(b))
# print(a)
# print(b)

# print(b[0])

# # print(b[0][::-1])
# print(a[1:9:3])


# for items in b:
#     print( len(items))
# print(b)

# print('e' in a)

# 'a' in a
# 'e' in a
# 'i' in a
# 'o' in a
# 'u' in a

# print(len(a))

# vowels_count = a.count('a') + a.count('e') + a.count('i') + a.count('o') + a.count('u')
# print(vowels_count)
# print(len(a) - vowels_count)

# vowels = "aeiou"
# vowels_count = 0
# for items in a:
#     if items in vowels:
#         print(items)
#         vowels_count += 1

# print(vowels_count)
# len('He')

# for items in


string1 = "My name is Kushal Bogati"

# string1["start":"end":"step"]
print(string1[::-1])

# "My name is Kushal Bogati"


def helo(a, b):
    return a, b


c, d = helo("hii", "say")

print(c)
print(d)
