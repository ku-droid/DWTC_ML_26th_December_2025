# args : arguments
# kwargs : key word arguments


# *args
# **kwargs


def sum(*args):
    print(type(args))
    sum_all = 0
    for items in args:
        sum_all = sum_all + items

    print(sum_all)

a = [1, 2, 3, 4, 5]


def sum(a):
    sum = 0
    for items in a:
        sum += items
    return sum


print(sum(a))


# def calculator(*args, **kwargs):
#     print(kwargs)
#     op = kwargs.get("operator", None)

#     if op == "+":
#         summation = sum(args)
#         print(summation)
#     if op == "-":
#         summation = sub(args)
#         print(summation)

#     if op == "*":
#         summation = mul(args)
#         print(summation)

#     else:
#         print("no operator found")


# calculator(1, 2, 3, 4, 5, 6, operator="+", skip_sum=True)


# # def multiply(**kwargs):
# #     print(type(kwargs))


# # sum(1, 2, 3, 4, 5, 6, 7, 8)
# # multiply(a=1, b=2, c=3)
