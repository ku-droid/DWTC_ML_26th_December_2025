# def my_decorator(func):
#     def wrapper():
#         print("Something before the function runs")
#         func()  # Call the original function
#         print("Something after the function runs")

#     return wrapper


# def say_hello():
#     print("Hello!")


# def before(func):
#     def wrapper():
#         print("before the function")
#         func()
#         print("after the function")

#     return wrapper


# say_hello = my_decorator(say_hello)
# say_hello()


# @my_decorator  # Pythonic way
# def say_hello():
#     print("Hello!")


# say_hello()


import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.4f} seconds")
        return result

    return wrapper


@timer()
def compute_sum(n):
    return sum(range(n))


sum = compute_sum(1000000)

print(sum)

current_user = {"id": 1, "username": "user1", "password": "abc", "role": "user"}


def role(role):
    def decorator(func):
        def wrapper(current_user, *args, **kwargs):
            if current_user["role"] == role:
                return func(*args, **kwargs)

        wrapper

    return decorator


@role("admin")
def withdraw(current_user, amount):
    print("amount withdrawn")
