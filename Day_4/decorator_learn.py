def decorator_function(original_function):
    def wrapper_function(a, b):
        print("Your function started here")
        if a == 4 and b == 3:
            return 7
        output_org_function = original_function(a, b)
        print("Your function end here")
        return output_org_function

    return wrapper_function


@decorator_function
def add(a, b):
    return a + b


@decorator_function
def sub(a, b):
    return a - b


added_value = add(1, 3)

print(added_value)

sub_value = sub(1, 3)

print(sub_value)


# added_value = add_function(2, 3)

# print(added_value)
