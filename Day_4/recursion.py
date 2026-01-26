def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


print(factorial_iterative(5))  # Output: 120


def factorial_recursive(n):
    if n == 0 or n == 1:  # Base case
        return 1
    else:
        return n * factorial_recursive(n - 1)  # Recursive call


print(factorial_recursive(5))  # Output: 120
