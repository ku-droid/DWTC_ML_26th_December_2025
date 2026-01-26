# snake_case
list1 = [1, 2, 3, 4]


# def say_hello(name):
#     """this function says hello to the user given in the argument"""
#     # stmt
#     return "hello " + name


# positional follows keyword arguments follows default
def say_hello(name, surname, roll_no=1):  # parameter
    b = f"hello {name} {surname}"
    b = b + f"\nyour roll no is {roll_no} "
    return b


a = say_hello(1, "kushal", "bogati")

# keyword arguments
a = say_hello(surname="kushal", surname="bogati")

print(a)
# word = say_hello("kushal")
# print(word)
