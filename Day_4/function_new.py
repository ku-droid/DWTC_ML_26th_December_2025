# from say_hello import say_hello

# print(say_hello.__doc__)
# say_hello("kushl")
# say_hello("suraj")
# say_hello("sarbin")

# snakecase

# reuse print
#  kushal
# bogati
# kushal bogati

print("positional")


def hello(name, surname):
    print(f"hello {name} {surname}")


hello("bogati", "kushal")

# positional argument


# positional, keyword , default
print("keyword")


def hello(name, surname):
    print(f"hello {name} {surname}")


hello(surname="bogati", name="kushal")

# default
print("default")


def hello(name="kushal", surname="bogati"):
    print(f"hello {name} {surname}")


hello()


# positional, keyword, default
