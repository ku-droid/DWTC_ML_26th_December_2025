# while True:
#     input_a = input("Enter your first number")
#     input_b = input("Enter your second number")

#     try:
#         input_a = int(input_a)
#         input_b = int(input_b)
#         print(input_a / input_b)

#     except ZeroDivisionError as e:
#         print("Please dont give zero as input")
#         print("Error occoured", e)

#     except ValueError as e:
#         print("Value error occoured", e)

#     except Exception as e:
#         print(f"Error occoured", e)

#     finally:
#         print("lets continue")


def sum(*args):
    sum = 0
    for items in args:
        sum += items


def calculator(operator, *args):
    if operator == "+":
        sum = sum(*args)
    return sum


while True:
    op = input("enter your operator")

    numbers = []
    inp = ""
    while inp != "exit":
        input_numbers = input("enter the numbers to sum")

        if input_numbers == "exit":
            break

        numbers.append(input_numbers)

    sum(*numbers)
