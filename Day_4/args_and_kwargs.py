# args arguments
# kwargs key word arguments


def sum(a, b):
    return a + b

sum(1,2)
sum(b=1, a=2)


args = (1, 2, 3)
kwargs = {"a": 1, "b": 2, "c": 3}


def sum_args(*args):
    sum = 0
    # args = (1,2,3,4,5,6)
    print(type(args))
    for i in args:
        sum = sum + i
    return sum


def sum_kwargs(**kwargs):
    print(type(kwargs))

    # kwargs = {"a":1, "b":2, "c":4}

    for k, v in kwargs.items():
        print(f"key is {k}")
        print(f"value is {v}")
        print("one loop finished")


a = sum_args(1, 2, 3, 4, 5, 6, 7)

print(a)

b = sum_kwargs(a=1, b=2, c=4)
