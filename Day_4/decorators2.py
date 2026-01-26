def log(func):
    def wrapper(*args, **kwargs):
        print("this is the starting")
        a = func(*args, **kwargs)
        print("this is the ending")
        return a

    return wrapper


# @log
def say(a):
    print(f"Hello{a}")


say_hello = log(say)

say_hello("kushal")


# say("kushal")
