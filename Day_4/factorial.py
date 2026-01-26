def factorial(n):
    if n == 1:
        return "1", 1
    else:
        expr, value = factorial(n - 1)
        new_expr = f"{n} * ({expr})"
        print(f"Building: {new_expr}")
        return new_expr, n * value

expression, result = factorial(5)
print("\nFinal Expression:")
print(f"{expression} = {result}")


factorial(5)
5 * factorial(4)
5 * 4 * factorial(3)
5 * 4 * 3 *factorial(2)
5 * 4 * 3 * 2 * factorial(1)
5 * 4 * 3 * 2 * 1 

0, 1, 1, 2 , 3 , 5

n = 10


def fibo(a, b):
    if a >=n:
        return a + b
    c = a+ b
    fibo(b, c)


